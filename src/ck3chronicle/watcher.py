"""Auditable CK3 process lifecycle monitoring and copy-only capture triggers."""
from __future__ import annotations

import ctypes
import json
import os
import platform
import re
import subprocess
import tempfile
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, TypeVar

from .runtime_logging import (configure_runtime_logging, close_runtime_logging,
                              get_logger, runtime_log_path, watcher_event)

from .harvester import (
    InvalidCaptureInput,
    EARLY_PLAYSET_SECONDS,
    UnstableCapture,
)

T = TypeVar("T")
EventSink = Callable[[str, dict[str, Any]], None]
EVENT_VERSION = 2
WINDOWS_FILETIME_UNIX_EPOCH_TICKS = 116_444_736_000_000_000
SIGNED_64_MAX = (1 << 63) - 1
CK3_CRASH_FOLDER_PATTERN = re.compile(r"^ck3_\d{8}_\d{6}$", re.IGNORECASE)


class ProcessProbeError(RuntimeError):
    """The operating system process inventory could not be read safely."""


class WatcherAlreadyRunning(RuntimeError):
    """Another watcher holds the runtime's operating-system lock."""


@dataclass(frozen=True)
class ProcessIdentity:
    """A particular operating-system process, not merely a running Boolean."""

    pid: int
    image_name: str
    started_ns: int | None = None

    def as_dict(self) -> dict[str, Any]:
        return {
            "pid": self.pid,
            "image_name": self.image_name,
            "started_ns": self.started_ns,
        }


@dataclass(frozen=True)
class CrashInventory:
    """One cheap directory-only snapshot; no crash log bytes are read."""

    root: Path
    available: bool
    folders: tuple[tuple[str, int], ...]
    failure_code: str | None = None
    error_type: str | None = None
    error: str | None = None

    def event_fields(self) -> dict[str, Any]:
        """Return a durable, content-free account of this path observation."""
        return {
            "operation": "scan_crash_inventory",
            "root": str(self.root),
            "available": self.available,
            "folder_count": len(self.folders),
            "folders": [
                {
                    "name": name,
                    "path": str(self.root / name),
                    "mtime_ns": mtime_ns,
                }
                for name, mtime_ns in self.folders
            ],
            "failure_code": self.failure_code,
            "error_type": self.error_type,
            "error": self.error,
        }


def scan_crash_inventory(root: Path) -> CrashInventory:
    """List crash directory identities without copying or hashing their logs."""
    directory = Path(root).resolve()
    try:
        if not directory.is_dir():
            return CrashInventory(
                directory,
                False,
                (),
                failure_code="configured_crash_root_not_directory",
                error_type="NotADirectoryError",
                error=f"configured crash root is not a directory: {directory}",
            )
        folders = tuple(
            sorted(
                (
                    (child.name, child.stat().st_mtime_ns)
                    for child in directory.iterdir()
                    if child.is_dir()
                    and not child.is_symlink()
                    and CK3_CRASH_FOLDER_PATTERN.fullmatch(child.name)
                ),
                key=lambda item: item[0],
            )
        )
        return CrashInventory(directory, True, folders)
    except OSError as exc:
        return CrashInventory(
            directory,
            False,
            (),
            failure_code="crash_inventory_unavailable",
            error_type=type(exc).__name__,
            error=str(exc),
        )


def infer_termination_from_crashes(
    baseline: CrashInventory | None,
    current: CrashInventory,
) -> tuple[str, dict[str, Any] | None]:
    """Infer crash/normal only when both directory inventories are trustworthy."""
    if baseline is None or not baseline.available or not current.available:
        return "unknown", None
    before_names = {name for name, _mtime_ns in baseline.folders}
    created = [
        (name, mtime_ns)
        for name, mtime_ns in current.folders
        if name not in before_names
    ]
    if not created:
        return "normal", None
    name, _mtime_ns = max(created, key=lambda item: (item[1], item[0]))
    return "crash", {
        "folder_name": name,
        "folder_path": str(current.root / name),
        "detected_at": datetime.now(timezone.utc).isoformat(),
        "association_method": "new_crash_folder_during_observed_run",
        "confidence": "high" if len(created) == 1 else "ambiguous",
        "candidate_count": len(created),
    }


@dataclass(frozen=True)
class WatchTransition:
    """A state change produced by one process observation."""

    kind: str
    previous: ProcessIdentity | None
    current: ProcessIdentity | None


@dataclass
class WatchState:
    """Track the exact CK3 process identity across observations."""

    initialized: bool = False
    active_process: ProcessIdentity | None = None

    def observe(self, process: ProcessIdentity | None) -> WatchTransition | None:
        if not self.initialized:
            self.initialized = True
            self.active_process = process
            return WatchTransition(
                "initial_running" if process is not None else "initial_absent",
                None,
                process,
            )

        previous = self.active_process
        if previous == process:
            return None
        self.active_process = process
        if previous is None and process is not None:
            return WatchTransition("game_started", None, process)
        if previous is not None and process is None:
            return WatchTransition("game_exited", previous, None)
        return WatchTransition("process_replaced", previous, process)


@dataclass(frozen=True)
class _ProcessEntry:
    pid: int
    image_name: str


def _windows_process_entries() -> tuple[_ProcessEntry, ...]:
    """Enumerate Windows process IDs and executable names with Toolhelp32."""
    from ctypes import wintypes

    class PROCESSENTRY32W(ctypes.Structure):
        _fields_ = [
            ("dwSize", wintypes.DWORD),
            ("cntUsage", wintypes.DWORD),
            ("th32ProcessID", wintypes.DWORD),
            ("th32DefaultHeapID", ctypes.c_size_t),
            ("th32ModuleID", wintypes.DWORD),
            ("cntThreads", wintypes.DWORD),
            ("th32ParentProcessID", wintypes.DWORD),
            ("pcPriClassBase", wintypes.LONG),
            ("dwFlags", wintypes.DWORD),
            ("szExeFile", wintypes.WCHAR * 260),
        ]

    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    create_snapshot = kernel32.CreateToolhelp32Snapshot
    create_snapshot.argtypes = [wintypes.DWORD, wintypes.DWORD]
    create_snapshot.restype = wintypes.HANDLE
    process_first = kernel32.Process32FirstW
    process_first.argtypes = [wintypes.HANDLE, ctypes.POINTER(PROCESSENTRY32W)]
    process_first.restype = wintypes.BOOL
    process_next = kernel32.Process32NextW
    process_next.argtypes = [wintypes.HANDLE, ctypes.POINTER(PROCESSENTRY32W)]
    process_next.restype = wintypes.BOOL
    close_handle = kernel32.CloseHandle
    close_handle.argtypes = [wintypes.HANDLE]
    close_handle.restype = wintypes.BOOL

    handle = create_snapshot(0x00000002, 0)  # TH32CS_SNAPPROCESS
    invalid_handle = ctypes.c_void_p(-1).value
    if handle in (None, invalid_handle):
        raise ProcessProbeError(
            f"Windows process snapshot failed: {ctypes.get_last_error()}"
        )
    entries: list[_ProcessEntry] = []
    try:
        entry = PROCESSENTRY32W()
        entry.dwSize = ctypes.sizeof(PROCESSENTRY32W)
        if not process_first(handle, ctypes.byref(entry)):
            raise ProcessProbeError(
                f"Windows process enumeration failed: {ctypes.get_last_error()}"
            )
        while True:
            entries.append(_ProcessEntry(int(entry.th32ProcessID), entry.szExeFile))
            if not process_next(handle, ctypes.byref(entry)):
                error = ctypes.get_last_error()
                if error == 18:  # ERROR_NO_MORE_FILES
                    break
                raise ProcessProbeError(
                    f"Windows process enumeration failed: {error}"
                )
    finally:
        close_handle(handle)
    return tuple(entries)


def _windows_filetime_ticks_to_unix_ns(ticks: int) -> int | None:
    """Convert Windows 100-ns FILETIME ticks to signed-safe Unix nanoseconds."""
    if ticks < WINDOWS_FILETIME_UNIX_EPOCH_TICKS:
        return None
    value = (ticks - WINDOWS_FILETIME_UNIX_EPOCH_TICKS) * 100
    return value if value <= SIGNED_64_MAX else None


def _windows_process_started_ns(pid: int) -> int | None:
    """Return a Windows process creation timestamp, retaining PID-only fallback."""
    from ctypes import wintypes

    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    open_process = kernel32.OpenProcess
    open_process.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
    open_process.restype = wintypes.HANDLE
    get_process_times = kernel32.GetProcessTimes
    get_process_times.argtypes = [
        wintypes.HANDLE,
        ctypes.POINTER(wintypes.FILETIME),
        ctypes.POINTER(wintypes.FILETIME),
        ctypes.POINTER(wintypes.FILETIME),
        ctypes.POINTER(wintypes.FILETIME),
    ]
    get_process_times.restype = wintypes.BOOL
    close_handle = kernel32.CloseHandle
    close_handle.argtypes = [wintypes.HANDLE]
    close_handle.restype = wintypes.BOOL

    handle = open_process(0x1000, False, pid)  # PROCESS_QUERY_LIMITED_INFORMATION
    if not handle:
        return None
    try:
        creation = wintypes.FILETIME()
        exit_time = wintypes.FILETIME()
        kernel = wintypes.FILETIME()
        user = wintypes.FILETIME()
        if not get_process_times(
            handle,
            ctypes.byref(creation),
            ctypes.byref(exit_time),
            ctypes.byref(kernel),
            ctypes.byref(user),
        ):
            return None
        ticks = (creation.dwHighDateTime << 32) | creation.dwLowDateTime
        return _windows_filetime_ticks_to_unix_ns(ticks)
    finally:
        close_handle(handle)


def find_process(process_name: str = "ck3.exe") -> ProcessIdentity | None:
    """Return the identity of an exact process name, or ``None`` when absent."""
    system = platform.system()
    wanted = process_name.casefold()
    if system == "Windows":
        matches = [
            entry
            for entry in _windows_process_entries()
            if entry.image_name.casefold() == wanted
        ]
        if not matches:
            return None
        entry = max(matches, key=lambda item: item.pid)
        return ProcessIdentity(
            pid=entry.pid,
            image_name=entry.image_name,
            started_ns=_windows_process_started_ns(entry.pid),
        )
    if system == "Linux":
        proc = Path("/proc")
        for child in sorted(proc.iterdir(), key=lambda path: path.name):
            if not child.name.isdigit():
                continue
            try:
                image_name = (child / "comm").read_text(encoding="utf-8").strip()
                if image_name.casefold() != wanted:
                    continue
                fields = (child / "stat").read_text(encoding="utf-8").split()
                started_ns = int(fields[21]) if len(fields) > 21 else None
                return ProcessIdentity(int(child.name), image_name, started_ns)
            except (OSError, UnicodeError, ValueError):
                continue
        return None
    completed = subprocess.run(
        ["ps", "-A", "-o", "pid=,comm="],
        check=False,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if completed.returncode != 0:
        raise ProcessProbeError(completed.stderr.strip() or "process inventory failed")
    for line in completed.stdout.splitlines():
        fields = line.strip().split(maxsplit=1)
        if len(fields) == 2 and Path(fields[1]).name.casefold() == wanted:
            return ProcessIdentity(int(fields[0]), Path(fields[1]).name)
    return None


def is_process_running(process_name: str = "ck3.exe") -> bool:
    """Compatibility wrapper for one-shot capture safety checks."""
    return find_process(process_name) is not None


class EventJournal:
    """Persist lifecycle events while keeping only the latest heartbeat."""

    def __init__(self, dest_root: Path, *, cleanup_heartbeat: bool = True):
        import threading
        watch_root = Path(dest_root) / "watch"
        watch_root.mkdir(parents=True, exist_ok=True)
        self._root = dest_root
        self._startup_pid = None if cleanup_heartbeat else os.getpid()
        self.path = runtime_log_path(runtime_root=dest_root, startup_pid=self._startup_pid)
        self.heartbeat_path = watch_root / "watcher-heartbeat.json"
        self._handler = None
        self._logger = get_logger('watcher')
        self._cleanup_heartbeat = cleanup_heartbeat
        self._event_lock = threading.RLock()

    def __enter__(self) -> EventJournal:
        self._handler = configure_runtime_logging(runtime_root=self._root, startup_pid=self._startup_pid)
        return self

    def emit(self, event: str, fields: dict[str, Any]) -> None:
        with self._event_lock:
            self._emit(event, fields)

    def _emit(self, event: str, fields: dict[str, Any]) -> None:
        if self._handler is None:
            raise RuntimeError("event journal is not open")
        record = {
            "schema_version": EVENT_VERSION,
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "event": event,
            "watcher_pid": os.getpid(),
            **fields,
        }
        if event == "heartbeat":
            self._replace_json(self.heartbeat_path, record)
            return
        watcher_event(self._logger, event, {key: value for key, value in record.items() if key != 'event'})

    @staticmethod
    def _replace_json(path: Path, record: dict[str, Any]) -> None:
        fd, temporary_name = tempfile.mkstemp(prefix=f".{path.name}-", dir=path.parent)
        temporary = Path(temporary_name)
        try:
            with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
                json.dump(record, stream, sort_keys=True, separators=(",", ":"))
                stream.write("\n")
                stream.flush()
            os.replace(temporary, path)
        finally:
            if temporary.exists():
                temporary.unlink()

    def __exit__(self, exc_type, exc, traceback) -> None:
        if self._handler is not None:
            close_runtime_logging(self._handler)
            self._handler = None
        if not self._cleanup_heartbeat:
            return
        try:
            self.heartbeat_path.unlink()
        except FileNotFoundError:
            pass


class WatcherLease:
    """Hold a crash-releasing OS lock so only one watcher can observe a runtime."""

    def __init__(self, dest_root: Path, *, component: str = "watcher"):
        if component not in ("watcher", "exit_observer"):
            raise ValueError("unsupported leased component")
        self.path = Path(dest_root) / "watch" / f"{component}.lock"
        self._stream = None

    def __enter__(self) -> WatcherLease:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        stream = self.path.open("a+b")
        if stream.seek(0, os.SEEK_END) == 0:
            stream.write(b"\0")
            stream.flush()
        stream.seek(0)
        try:
            if platform.system() == "Windows":
                import msvcrt

                msvcrt.locking(stream.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl

                fcntl.flock(stream.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as exc:
            stream.close()
            raise WatcherAlreadyRunning(
                f"another ck3chronicle watcher already holds {self.path}"
            ) from exc
        self._stream = stream
        return self

    def __exit__(self, exc_type, exc, traceback) -> None:
        if self._stream is None:
            return
        try:
            self._stream.seek(0)
            if platform.system() == "Windows":
                import msvcrt

                msvcrt.locking(self._stream.fileno(), msvcrt.LK_UNLCK, 1)
            else:
                import fcntl

                fcntl.flock(self._stream.fileno(), fcntl.LOCK_UN)
        finally:
            self._stream.close()
            self._stream = None


def _process_fields(process: ProcessIdentity | None) -> dict[str, Any]:
    return {"process": process.as_dict() if process is not None else None}


def watch_sessions(
    *,
    logs_root: Path,
    capture: Callable[[str, ProcessIdentity | None], T],
    process_probe: Callable[[], ProcessIdentity | None],
    event_sink: EventSink | None = None,
    on_capture: Callable[[T, str], None] | None = None,
    on_error: Callable[[Exception, str], None] | None = None,
    on_tick: Callable[[], None] | None = None,
    on_progress: Callable[[str, dict[str, Any]], None] | None = None,
    on_session_start: Callable[[ProcessIdentity], None] | None = None,
    on_playset: Callable[[ProcessIdentity], None] | None = None,
    poll_seconds: float = 1.0,
    heartbeat_seconds: float = 30.0,
    stop_requested: Callable[[], bool] = lambda: False,
    sleep: Callable[[float], None] = time.sleep,
    monotonic: Callable[[], float] = time.monotonic,
) -> int:
    """Capture playset once after three minutes; publish logs only after exit."""
    resolved_logs_root = Path(logs_root).resolve()
    if poll_seconds <= 0:
        raise ValueError("poll_seconds must be positive")
    if heartbeat_seconds <= 0:
        raise ValueError("heartbeat_seconds must be positive")

    def emit(event: str, **fields: Any) -> None:
        if event_sink is not None:
            event_sink(event, fields)

    state = WatchState()
    captures = 0
    polls = 0
    last_transition = datetime.now(timezone.utc).isoformat()
    last_heartbeat = monotonic()
    playset_due: float | None = None

    def attempt_capture(trigger: str, process: ProcessIdentity | None) -> None:
        nonlocal captures
        if on_progress is not None:
            on_progress("capture", {"polls": polls, "trigger": trigger})
        emit(
            "capture_started",
            trigger=trigger,
            stage="protect_live_logs",
            paths={"logs_root": str(resolved_logs_root)},
            **_process_fields(process),
        )
        try:
            result = capture(trigger, process)
        except Exception as exc:
            failure_context = getattr(exc, "watcher_context", None)
            if not isinstance(failure_context, dict):
                failure_context = {}
            emit(
                "capture_failed",
                trigger=trigger,
                status="failed_closed",
                reason_code=getattr(
                    exc,
                    "watcher_error_code",
                    "capture_operation_failed",
                ),
                stage=getattr(exc, "watcher_stage", "protect_live_logs"),
                error_type=type(exc).__name__,
                error=str(exc),
                retryable=isinstance(exc, (InvalidCaptureInput, UnstableCapture)),
                paths={
                    "logs_root": str(resolved_logs_root),
                    **failure_context,
                },
                **_process_fields(process),
            )
            if event_sink is not None:
                setattr(exc, 'watcher_traceback_recorded', True)
            if isinstance(exc, (InvalidCaptureInput, UnstableCapture)):
                if on_error is not None:
                    on_error(exc, trigger)
                return
            raise
        captures += 1
        result_path = getattr(result, "dest_dir", None)
        file_stats = tuple(getattr(result, "file_stats", ()) or ())
        emit(
            "capture_completed",
            trigger=trigger,
            status="protected",
            stage="protect_live_logs",
            pending_dir=str(result_path) if result_path is not None else None,
            files_copied=getattr(result, "files_copied", None),
            bytes_copied=sum(int(getattr(item, "bytes", 0)) for item in file_stats),
            paths={
                "logs_root": str(resolved_logs_root),
                "pending_dir": str(result_path) if result_path is not None else None,
            },
            **_process_fields(process),
        )
        if on_capture is not None:
            on_capture(result, trigger)

    try:
        while not stop_requested():
            try:
                observed = process_probe()
            except Exception as exc:
                emit(
                    "probe_failed",
                    status="failed_closed",
                    reason_code="process_inventory_unavailable",
                    stage="observe_process",
                    error_type=type(exc).__name__,
                    error=str(exc),
                    retryable=False,
                )
                if event_sink is not None:
                    setattr(exc, 'watcher_traceback_recorded', True)
                raise
            observed_tick = monotonic()
            polls += 1
            transition = state.observe(observed)
            if transition is not None:
                last_transition = datetime.now(timezone.utc).isoformat()
                if transition.kind == "initial_absent":
                    emit("watcher_started", state="absent", process=None)
                    emit("watcher_ready", state="awaiting_game_start")
                elif transition.kind == "initial_running":
                    emit(
                        "watcher_started",
                        state="attached_to_existing_process",
                        **_process_fields(transition.current),
                    )
                elif transition.kind == "game_started":
                    emit("game_started", **_process_fields(transition.current))
                elif transition.kind == "game_exited":
                    emit("game_exited", **_process_fields(transition.previous))
                    attempt_capture("process_exit", transition.previous)
                else:
                    emit(
                        "process_replaced",
                        previous_process=(
                            transition.previous.as_dict()
                            if transition.previous is not None
                            else None
                        ),
                        current_process=(
                            transition.current.as_dict()
                            if transition.current is not None
                            else None
                        ),
                    )

                if transition.current is not None and transition.kind in {
                    "initial_running", "game_started", "process_replaced"
                }:
                    playset_due = observed_tick + EARLY_PLAYSET_SECONDS
                    if on_session_start:
                        on_session_start(transition.current)
                elif transition.kind == "game_exited":
                    playset_due = None

            if (on_playset is not None and state.active_process is not None
                    and playset_due is not None and monotonic() >= playset_due):
                playset_due = None
                if on_progress is not None:
                    on_progress("early_playset", {"polls": polls})
                try:
                    on_playset(state.active_process)
                except Exception as exc:
                    emit("early_playset_failed", error_type=type(exc).__name__,
                         error=str(exc), **_process_fields(state.active_process))
            if on_tick is not None:
                on_tick()
            if on_progress is not None:
                on_progress("observing", {"polls": polls, "captures": captures,
                    "process": _process_fields(state.active_process)["process"]})
            now = monotonic()
            if now - last_heartbeat >= heartbeat_seconds:
                emit(
                    "heartbeat",
                    state="running" if state.active_process is not None else "absent",
                    polls=polls,
                    last_transition_utc=last_transition,
                    **_process_fields(state.active_process),
                )
                last_heartbeat = now
            if not stop_requested():
                sleep(poll_seconds)
    finally:
        emit(
            "watcher_stopped",
            state="running" if state.active_process is not None else "absent",
            polls=polls,
            **_process_fields(state.active_process),
        )
    return captures
