"""Protect CK3 logs and expose neutral retained-input helpers."""
from __future__ import annotations

import hashlib
import json
import os
import secrets
import shutil
import stat
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

from .playset import PLAYSET_FILENAME, PlaysetMember, PlaysetTemplate

LOG_NAMES = ("error.log",)
MANIFEST_NAME = "manifest.json"
CAPTURE_METADATA_NAME = "capture-metadata.json"
EARLY_PLAYSET_SECONDS = 180.0


class SessionCapture:
    """One observed session's early debug evidence and ordinary exit capture.

    Never resumes saved sessions or reads historical snapshot directories.
    """

    def __init__(self, logs_root: Path, runtime_root: Path, *, process: dict[str, Any],
                 roots: dict[str, Path], event_sink=None):
        self.logs_root = Path(logs_root)
        self.runtime_root = Path(runtime_root)
        self.process = dict(process)
        self.roots = roots
        self.emit = event_sink or (lambda *_: None)
        self.observed_at = datetime.now(timezone.utc).isoformat()
        self.session_id = secrets.token_hex(16)
        self.directory = self.runtime_root / "session-playsets" / self.session_id
        self.early_source = None
        self.early_attempted = False

    def capture_playset(self, *, abort_if: Callable[[], bool]) -> None:
        from .playset import extract_playset

        if self.early_attempted:
            return
        self.early_attempted = True
        if abort_if():
            raise UnstableCapture("CK3 identity changed before early playset capture")
        self.directory.mkdir(parents=True, exist_ok=False)
        staging = _make_inheriting_staging_directory(self.directory, ".copying-")
        captured_at = datetime.now(timezone.utc).isoformat()
        _snapshot_json(staging / "attempt.json", dict(session_id=self.session_id,
            process=self.process, observed_at=self.observed_at, captured_at=captured_at,
            source_file=str(self.logs_root / "debug.log")))
        info = _copy_snapshot(self.logs_root / "debug.log", staging / "debug.log",
                              started_ns=self.process.get("started_ns"))
        warnings = []
        members = extract_playset(staging / "debug.log", roots=self.roots,
                                  on_warning=warnings.append)
        if any(warning.get("reason_code") == "no_mount_emissions" for warning in warnings):
            raise InvalidCaptureInput("early debug evidence has no playset mount emissions")
        if abort_if():
            raise UnstableCapture("CK3 identity changed during early playset capture")
        evidence = dict(kind="early_session", session_id=self.session_id,
                        process=self.process, observed_at=self.observed_at,
                        captured_at=captured_at, debug_log="playset-source/debug.log",
                        debug_log_sha256=hash_file(staging / "debug.log"))
        _snapshot_json(staging / "evidence.json", dict(evidence,
            source_file=str(self.logs_root / "debug.log"), source_stat=info,
            members=[member.__dict__ for member in members], warnings=warnings))
        ready = self.directory / "early"
        staging.rename(ready)
        self.early_source = (ready, evidence, members, warnings)
        self.emit("session_playset_created", dict(evidence,
            evidence_directory=str(ready), member_count=len(members)))

    def finalize(self, *, capture_metadata: dict[str, Any], crash_folder=None,
                 abort_if=None) -> PendingCapture:
        metadata = dict(capture_metadata, process=self.process,
                        session_id=self.session_id, session_observed_at=self.observed_at)

        def complete(directory, capture_id, captured_at):
            complete_captured_playset(directory, captured_at=captured_at,
                roots=self.roots, early_source=self.early_source, event_sink=self.emit)

        return spool_logs(self.logs_root, self.runtime_root, capture_metadata=metadata,
                          crash_folder=crash_folder, abort_if=abort_if,
                          include_debug=True, on_logs_copied=complete)


def complete_captured_playset(directory: Path, *, captured_at: str,
                              roots: dict[str, Path], early_source=None,
                              event_sink=None) -> None:
    """Attach truthful source evidence; context failure never drops diagnostics."""
    from .playset import extract_playset

    emit = event_sink or (lambda *_: None)
    metadata_path = directory / CAPTURE_METADATA_NAME
    metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
    warnings = []
    try:
        debug_path = directory / "debug.log"
        if early_source is not None:
            source, evidence, members, warnings = early_source
            target = directory / "playset-source"
            target.mkdir()
            _copy_exact(source / "debug.log", target / "debug.log")
            _copy_exact(source / "evidence.json", target / "evidence.json")
            debug_path = target / "debug.log"
            if hash_file(debug_path) != evidence["debug_log_sha256"]:
                raise UnstableCapture("protected early debug evidence changed")
            metadata["playset_source"] = evidence
            captured_at = evidence["captured_at"]
        else:
            started_ns = (metadata.get("process") or {}).get("started_ns")
            if os.name == "nt" and started_ns and debug_path.stat().st_mtime_ns < started_ns:
                raise InvalidCaptureInput("exit debug evidence predates this CK3 process")
            members = extract_playset(debug_path, roots=roots, on_warning=warnings.append)
            if any(warning.get("reason_code") == "no_mount_emissions" for warning in warnings):
                raise InvalidCaptureInput("exit debug evidence has no playset mount emissions")
        write_playset_template(directory, captured_at=captured_at, members=members,
                               debug_path=debug_path)
    except Exception as exc:
        (directory / PLAYSET_FILENAME).unlink(missing_ok=True)
        metadata["playset_capture_failure"] = dict(error_type=type(exc).__name__, error=str(exc))
        emit("playset_template_failed", dict(metadata["playset_capture_failure"],
             staging_dir=str(directory), status="diagnostic_capture_retained"))
    if warnings:
        metadata["playset_metadata_warnings"] = warnings
        for warning in warnings:
            emit("playset_metadata_warning", warning)
    _snapshot_json(metadata_path, metadata)

def _open_session_source(path: Path):
    """Read without denying CK3 writes, deletion or rotation on Windows."""
    if path.is_symlink():
        raise InvalidCaptureInput(f"linked session source refused: {path}")
    if os.name != "nt":
        stream = path.open("rb", buffering=0)
    else:
        import ctypes
        import msvcrt
        from ctypes import wintypes

        kernel = ctypes.WinDLL("kernel32", use_last_error=True)
        create = kernel.CreateFileW
        create.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD,
                           wintypes.LPVOID, wintypes.DWORD, wintypes.DWORD,
                           wintypes.HANDLE]
        create.restype = wintypes.HANDLE
        close = kernel.CloseHandle
        close.argtypes = [wintypes.HANDLE]
        close.restype = wintypes.BOOL
        handle = create(str(path), 0x80000000, 7, None, 3, 0x80, None)
        if handle == ctypes.c_void_p(-1).value:
            raise ctypes.WinError(ctypes.get_last_error())
        try:
            descriptor = msvcrt.open_osfhandle(handle, os.O_RDONLY | os.O_BINARY)
        except BaseException:
            close(handle)
            raise
        stream = os.fdopen(descriptor, "rb", buffering=0)
    try:
        if not stat.S_ISREG(os.fstat(stream.fileno()).st_mode):
            raise InvalidCaptureInput(f"session source is not a regular file: {path}")
    except BaseException:
        stream.close()
        raise
    return stream


# Full copies are retained deliberately for review of final concatenation.
SESSION_READ_BLOCK = 256 * 1024
SESSION_ANCHOR_BYTES = 4096
FIRST_SNAPSHOT_SECONDS = 180.0
SNAPSHOT_INTERVAL_SECONDS = 300.0


def _snapshot_json(path: Path, value: dict[str, Any]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("w", encoding="utf-8", newline="\n") as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2, sort_keys=True)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(temporary, path)


def _snapshot_anchors(stream, end: int) -> tuple[bytes, bytes]:
    size = min(end, SESSION_ANCHOR_BYTES)
    stream.seek(0)
    prefix = stream.read(size)
    stream.seek(end - size)
    return prefix, stream.read(size)


def _copy_snapshot(source: Path, target: Path, *, started_ns: int | None) -> dict[str, Any]:
    """Copy the opening length, permitting appends while CK3 is running."""
    with _open_session_source(source) as reader:
        before = os.fstat(reader.fileno())
        if os.name == "nt" and started_ns and before.st_mtime_ns < started_ns:
            raise InvalidCaptureInput(f"log predates this CK3 process: {source}")
        anchors = _snapshot_anchors(reader, before.st_size)
        reader.seek(0)
        remaining = before.st_size
        with target.open("xb") as writer:
            while remaining:
                block = reader.read(min(SESSION_READ_BLOCK, remaining))
                if not block:
                    raise UnstableCapture(f"log shortened during snapshot: {source}")
                writer.write(block)
                remaining -= len(block)
            writer.flush()
            os.fsync(writer.fileno())
        after = os.fstat(reader.fileno())
        current = source.stat()
        with target.open("rb") as saved:
            unchanged = (anchors == _snapshot_anchors(saved, before.st_size)
                         == _snapshot_anchors(reader, before.st_size))
        if (after.st_size < before.st_size or not unchanged
                or (current.st_dev, current.st_ino) != (before.st_dev, before.st_ino)):
            raise UnstableCapture(f"log rewritten during snapshot: {source}")
    os.utime(target, ns=(before.st_atime_ns, before.st_mtime_ns))
    return {"bytes": before.st_size, "source_mtime_ns": before.st_mtime_ns,
            "device": before.st_dev, "file_id": before.st_ino}


def _snapshot_prefix_matches(previous: Path, current: Path) -> bool:
    """Compare only the beginning and end of the previously captured prefix."""
    length = previous.stat().st_size
    if current.stat().st_size < length:
        return False
    with previous.open("rb") as old, current.open("rb") as new:
        return _snapshot_anchors(old, length) == _snapshot_anchors(new, length)


def _remove_unfinished_line(stream) -> int:
    """Do not join a trailing fragment to a new file after a rewrite."""
    end = stream.tell()
    position = end
    while position:
        start = max(0, position - SESSION_READ_BLOCK)
        stream.seek(start)
        block = stream.read(position - start)
        last = block.rfind(b"\n")
        if last >= 0:
            position = start + last + 1
            break
        position = start
    stream.seek(position)
    stream.truncate()
    return end - position


class SessionSnapshots:
    """Full review snapshots and one final ordinary pending capture per session.

    Owned by the existing lifecycle thread/lease. Nothing below submits ingestion
    or writes SQL; only the final PendingCapture goes to WatcherProcessing.
    """

    def __init__(self, logs_root: Path, runtime_root: Path, *, process: dict[str, Any],
                 on_first_pair: Callable[[Path, str, str], None],
                 event_sink: Callable[[str, dict[str, Any]], None] | None = None,
                 session_directory: Path | None = None):
        self.logs_root = Path(logs_root).resolve()
        self.runtime_root = Path(runtime_root).resolve()
        self.process = dict(process)
        self.on_first_pair = on_first_pair
        self.emit = event_sink or (lambda event, fields: None)
        identity = {"logs_root": str(self.logs_root), "process": self.process}
        if process.get("started_ns") is None:
            identity["nonce"] = secrets.token_hex(16)
        key = hashlib.sha256(json.dumps(identity, sort_keys=True).encode()).hexdigest()[:32]
        self.directory = (Path(session_directory) if session_directory is not None
                          else self.runtime_root / "session-snapshots" / key)
        self.directory.mkdir(parents=True, exist_ok=True)
        self.state_path = self.directory / "session.json"
        if self.state_path.exists():
            self.state = json.loads(self.state_path.read_text(encoding="utf-8"))
        else:
            self.state = {"schema_version": 1, "session_id": key, **identity,
                          "detected_at": datetime.now(timezone.utc).isoformat()}
            _snapshot_json(self.state_path, self.state)

    def snapshots(self) -> list[Path]:
        return sorted(p for p in self.directory.glob("snapshot-*") if p.is_dir())

    def seconds_until_snapshot(self) -> float:
        snapshots = self.snapshots()
        if snapshots:
            record = json.loads((snapshots[-1] / "snapshot.json").read_text(encoding="utf-8"))
            anchor, interval = record["captured_at"], SNAPSHOT_INTERVAL_SECONDS
        else:
            anchor, interval = self.state["detected_at"], FIRST_SNAPSHOT_SECONDS
        elapsed = (datetime.now(timezone.utc) - datetime.fromisoformat(anchor)).total_seconds()
        return max(0.0, min(interval, interval - elapsed))

    def snapshot(self, *, trigger: str, abort_if: Callable[[], bool] | None = None) -> Path:
        if abort_if and abort_if():
            raise UnstableCapture("CK3 process identity changed before snapshot")
        existing = self.snapshots()
        number = int(existing[-1].name.removeprefix("snapshot-")) + 1 if existing else 1
        ready = self.directory / f"snapshot-{number:08d}"
        staging = _make_inheriting_staging_directory(self.directory, ".copying-")
        captured_at = datetime.now(timezone.utc).isoformat()
        record: dict[str, Any] = {"schema_version": 1, "trigger": trigger,
                                  "captured_at": captured_at, "files": {}, "failures": {}}
        for name in ("error.log", "debug.log"):
            temporary = staging / f".{name}.incomplete"
            try:
                info = _copy_snapshot(self.logs_root / name, temporary,
                                      started_ns=self.process.get("started_ns"))
                temporary.rename(staging / name)
                record["files"][name] = info
            except (OSError, CaptureError) as exc:
                record["failures"][name] = {"error_type": type(exc).__name__, "error": str(exc)}
                self.emit("session_snapshot_file_failed", {"file": name, "staging_dir": str(staging),
                          **record["failures"][name]})
        _snapshot_json(staging / "snapshot.json", record)
        if abort_if and abort_if():
            raise UnstableCapture(f"CK3 process identity changed; snapshot staging retained: {staging}")
        if not record["files"]:
            raise InvalidCaptureInput(f"no logs available for snapshot; staging retained: {staging}")
        # First successful pair owns membership, including across Watcher restart.
        first_template = next((p / PLAYSET_FILENAME for p in existing
                               if (p / PLAYSET_FILENAME).is_file()), None)
        if first_template is None and all(name in record["files"] for name in ("error.log", "debug.log")):
            self.on_first_pair(staging, ready.name, captured_at)
        staging.rename(ready)
        self.emit("session_snapshot_saved", {"session_id": self.directory.name,
                  "snapshot_dir": str(ready), "trigger": trigger,
                  "bytes_copied": sum(item["bytes"] for item in record["files"].values())})
        return ready

    def _assemble(self) -> Path:
        snapshots = self.snapshots()
        assembly = _make_inheriting_staging_directory(self.directory, ".assembly-")
        decisions: dict[str, Any] = {"schema_version": 1, "files": {}}
        for name in ("error.log", "debug.log"):
            sources = [p / name for p in snapshots if (p / name).is_file()]
            if not sources:
                continue
            entries = []
            previous = None
            previous_identity = None
            with (assembly / name).open("w+b") as output:
                for source in sources:
                    snapshot_record = json.loads((source.parent / "snapshot.json").read_text(encoding="utf-8"))
                    info = snapshot_record["files"][name]
                    identity = (info["device"], info["file_id"])
                    same_prefix = (previous is not None and identity == previous_identity
                                   and _snapshot_prefix_matches(previous, source))
                    offset = previous.stat().st_size if same_prefix else 0
                    trimmed = _remove_unfinished_line(output) if previous is not None and not same_prefix else 0
                    output_start = output.tell()
                    with source.open("rb") as reader:
                        reader.seek(offset)
                        shutil.copyfileobj(reader, output, SESSION_READ_BLOCK)
                    entries.append({"snapshot": source.parent.name, "source_offset": offset,
                                    "bytes_appended": source.stat().st_size - offset,
                                    "output_offset": output_start, "trailing_fragment_removed": trimmed})
                    previous = source
                    previous_identity = identity
                output.flush()
                os.fsync(output.fileno())
            last_stat = sources[-1].stat()
            os.utime(assembly / name, ns=(last_stat.st_atime_ns, last_stat.st_mtime_ns))
            decisions["files"][name] = entries
        _snapshot_json(assembly / "concatenation.json", decisions)
        return assembly

    def finalize(self, *, capture_metadata: dict[str, Any], crash_folder: Path | None = None,
                 abort_if: Callable[[], bool] | None = None, take_final_snapshot: bool = True) -> PendingCapture:
        published = self.state.get("publication")
        if published:
            path = Path(published)
            if not (path / "error.log").is_file():
                raise InvalidCaptureInput(f"published session capture no longer available: {path}")
            metadata = json.loads((path / CAPTURE_METADATA_NAME).read_text(encoding="utf-8"))
            names = tuple(n for n in ("error.log", "debug.log", "crash/exception.txt") if (path / n).is_file())
            return PendingCapture(path, metadata["captured_at"], len(names), names,
                                  tuple(PendingFileStat(n, (path / n).stat().st_size,
                                                        (path / n).stat().st_mtime_ns) for n in names))
        if take_final_snapshot:
            try:
                self.snapshot(trigger="process_exit", abort_if=abort_if)
            except (OSError, CaptureError) as exc:
                self.emit("session_final_snapshot_failed", {"session_id": self.directory.name,
                          "error_type": type(exc).__name__, "error": str(exc)})
                if not self.snapshots():
                    raise
        assembly = self._assemble()
        snapshots = self.snapshots()
        first_template = next((p / PLAYSET_FILENAME for p in snapshots
                               if (p / PLAYSET_FILENAME).is_file()), None)
        final_template = None

        def pair(directory: Path, capture_id: str, captured_at: str) -> None:
            nonlocal final_template
            if first_template is not None:
                template = json.loads(first_template.read_text(encoding="utf-8"))
                members = tuple(PlaysetMember(**member) for member in template["members"])
                final_template = write_playset_template(directory, captured_at=captured_at, members=members)

        metadata = {**capture_metadata, "process": self.process,
                    "observed_started_at": self.state["detected_at"],
                    "watcher_assembly": {"session_id": self.directory.name,
                        "snapshot_directory": str(self.directory), "snapshot_count": len(snapshots),
                        "concatenation": str(assembly / "concatenation.json"),
                        "playset_source": str(first_template) if first_template else None}}
        # The source is now protected, so a new CK3 start cannot invalidate it.
        result = spool_logs(assembly, self.runtime_root, capture_metadata=metadata,
                            crash_folder=crash_folder, include_debug=True, on_logs_copied=pair)
        self.state["publication"] = str(result.dest_dir)
        _snapshot_json(self.state_path, self.state)
        if final_template is not None:
            self.emit("playset_template_created", {
                "capture_id": result.dest_dir.name,
                "path": str(result.dest_dir / PLAYSET_FILENAME),
                "error_log_sha256": final_template.error_log_sha256,
                "debug_log_sha256": final_template.debug_log_sha256,
                "log_pair_id": final_template.log_pair_id, "member_count": len(final_template.members),
            })
        return result


class CaptureError(RuntimeError):
    """Base class for evidence-capture failures."""


class InvalidCaptureInput(CaptureError):
    """The source cannot represent a CK3 session."""


class UnstableCapture(CaptureError):
    """The live evidence changed while it was being captured."""


class ArchiveIntegrityError(CaptureError):
    """A finalized archive does not match its manifest identity."""


@dataclass(frozen=True)
class FileIdentity:
    bytes: int
    mtime_ns: int
    sha256: str


@dataclass(frozen=True)
class PendingFileStat:
    """Metadata captured from a protected copy without reading its contents."""

    name: str
    bytes: int
    source_mtime_ns: int


@dataclass(frozen=True)
class PendingCapture:
    """A protected pending copy awaiting pipeline processing and registration."""

    dest_dir: Path
    captured_at: str
    files_copied: int
    file_names: tuple[str, ...]
    file_stats: tuple[PendingFileStat, ...]
    debug_capture_failure: dict[str, Any] | None = None


def _make_inheriting_staging_directory(parent: Path, prefix: str) -> Path:
    """Create a collision-resistant staging directory with its parent's ACL.

    ``tempfile.mkdtemp`` deliberately applies an owner-only security descriptor
    on Windows. Renaming such a directory preserves that descriptor, which can
    make a published capture unreadable to a later ck3chronicle process. The
    runtime parent is the access-control authority, so staging children must
    inherit it.
    """
    for _attempt in range(100):
        candidate = parent / f"{prefix}{secrets.token_urlsafe(6)}"
        try:
            candidate.mkdir(mode=0o770)
        except FileExistsError:
            continue
        return candidate
    raise FileExistsError(f"could not allocate staging directory below {parent}")


def discover_logs(root: Path) -> list[Path]:
    """Return regular, non-symlink approved log files in canonical order."""
    found: list[Path] = []
    for name in LOG_NAMES:
        candidate = root / name
        if candidate.exists():
            if candidate.is_symlink() or not candidate.is_file():
                raise InvalidCaptureInput(f"evidence source is not a regular file: {name}")
            found.append(candidate)
    return found


def spool_logs(
    logs_root: Path,
    dest_root: Path,
    *,
    abort_if: Callable[[], bool] | None = None,
    capture_metadata: dict[str, Any] | None = None,
    crash_folder: Path | None = None,
    include_debug: bool = False,
    on_logs_copied: Callable[[Path, str, str], None] | None = None,
) -> PendingCapture:
    """Protect logs, optionally completing a paired template before publication.

    Files are copied in priority order into an unpublished ``.copying-*`` directory.
    A complete error copy can be published even if optional debug capture fails.
    Interrupted error copies remain visibly incomplete in staging.
    """
    root = Path(logs_root)
    if not root.is_dir():
        raise InvalidCaptureInput(f"logs directory does not exist: {root}")
    if abort_if is not None and abort_if():
        raise UnstableCapture("CK3 is running; refusing to copy live logs")

    log_files = discover_logs(root)
    if not any(path.name.casefold() == "error.log" for path in log_files):
        raise InvalidCaptureInput("mandatory error.log is missing")
    if (root / "error.log").stat().st_size == 0:
        raise InvalidCaptureInput("mandatory error.log is empty")
    if include_debug:
        log_files.append(root / "debug.log")

    pending_root = Path(dest_root) / "pending"
    pending_root.mkdir(parents=True, exist_ok=True)
    copying = _make_inheriting_staging_directory(pending_root, ".copying-")
    captured_at_dt = datetime.now(timezone.utc)
    copied_names: list[str] = []
    copied_stats: list[PendingFileStat] = []
    debug_failure = None

    for source in log_files:
        target = copying / (".debug.log.incomplete" if source.name == "debug.log" else source.name)
        try:
            if source.is_symlink() or not source.is_file():
                raise InvalidCaptureInput(f"mandatory log is missing or not a regular file: {source}")
            source_stat = _copy_stable_without_hash(source, target)
            if source.name == "debug.log":
                target.rename(copying / "debug.log")
        except Exception as exc:
            if source.name == "debug.log" and isinstance(exc, (OSError, CaptureError)):
                # The protected error log is independently useful. Never expose
                # a partial debug copy under the completed debug.log filename.
                partial = target.name if target.exists() else None
                debug_failure = {
                    "error_type": type(exc).__name__, "error": str(exc),
                    "source_file": str(source), "partial_file": partial,
                }
                continue
            setattr(
                exc,
                "capture_context",
                {
                    "logs_root": str(root.resolve()),
                    "pending_root": str(pending_root.resolve()),
                    "staging_dir": str(copying.resolve()),
                    "source_file": str(source.resolve()),
                    "staging_file": str(target.resolve()),
                },
            )
            setattr(exc, "capture_stage", "copy_live_log_file")
            raise
        copied_names.append(source.name)
        if source.name == "error.log":
            seconds, nanoseconds = divmod(source_stat.st_mtime_ns, 1_000_000_000)
            error_log_source_modified_at = (
                datetime.fromtimestamp(seconds, timezone.utc).strftime("%Y-%m-%dT%H:%M:%S")
                + f".{nanoseconds:09d}+00:00"
            )
        copied_stats.append(
            PendingFileStat(
                name=source.name,
                bytes=source_stat.st_size,
                source_mtime_ns=source_stat.st_mtime_ns,
            )
        )

    metadata = dict(capture_metadata or {})
    if debug_failure is not None:
        metadata["debug_capture_failure"] = debug_failure
    crash_exception = {
        "status": "not_applicable",
        "source_rel_path": None,
        "retained_path": None,
    }
    if crash_folder is not None:
        exception_source = Path(crash_folder) / "exception.txt"
        crash_exception["status"] = "absent"
        crash_exception["source_rel_path"] = "exception.txt"
        if exception_source.exists():
            exception_target = copying / "crash" / "exception.txt"
            try:
                if exception_source.is_symlink() or not exception_source.is_file():
                    raise InvalidCaptureInput(
                        "associated crash exception is not a regular file"
                    )
                _copy_exact(exception_source, exception_target)
            except Exception as exc:
                # The crash attachment is secondary evidence. Its failure must
                # not discard the already protected mandatory error.log.
                exception_target.unlink(missing_ok=True)
                try:
                    exception_target.parent.rmdir()
                except OSError:
                    pass
                crash_exception.update(
                    status="unavailable",
                    retained_path=None,
                    error_type=type(exc).__name__,
                    error=str(exc),
                )
            else:
                exception_stat = exception_target.stat()
                copied_names.append("crash/exception.txt")
                copied_stats.append(
                    PendingFileStat(
                        name="crash/exception.txt",
                        bytes=exception_stat.st_size,
                        source_mtime_ns=exception_stat.st_mtime_ns,
                    )
                )
                crash_exception.update(
                    status="captured",
                    retained_path="crash/exception.txt",
                )

    if abort_if is not None and abort_if():
        exc = UnstableCapture(
            f"CK3 restarted while copying logs; incomplete copy retained at {copying}"
        )
        setattr(
            exc,
            "capture_context",
            {
                "logs_root": str(root.resolve()),
                "pending_root": str(pending_root.resolve()),
                "staging_dir": str(copying.resolve()),
            },
        )
        setattr(exc, "capture_stage", "validate_completed_copy")
        raise exc

    ready_name = (
        captured_at_dt.strftime("%Y%m%dT%H%M%S.%fZ")
        + "-"
        + copying.name.removeprefix(".copying-")
    )
    metadata.update(
        {
            "schema_version": 1,
            "capture_id": ready_name,
            "captured_at": captured_at_dt.isoformat(),
            "error_log_source_modified_at": error_log_source_modified_at,
            "crash_exception": crash_exception,
        }
    )
    (copying / CAPTURE_METADATA_NAME).write_text(
        json.dumps(metadata, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    if on_logs_copied is not None:
        try:
            on_logs_copied(copying, ready_name, captured_at_dt.isoformat())
        except Exception as exc:
            setattr(exc, "capture_stage", "create_playset_template")
            setattr(exc, "capture_context", {"staging_dir": str(copying.resolve())})
            raise
    ready = pending_root / ready_name
    try:
        os.rename(copying, ready)
    except Exception as exc:
        setattr(
            exc,
            "capture_context",
            {
                "logs_root": str(root.resolve()),
                "pending_root": str(pending_root.resolve()),
                "staging_dir": str(copying.resolve()),
                "intended_pending_dir": str(ready.resolve()),
            },
        )
        setattr(exc, "capture_stage", "publish_pending_copy")
        raise
    return PendingCapture(
        dest_dir=ready,
        captured_at=captured_at_dt.isoformat(),
        files_copied=len(copied_names),
        file_names=tuple(copied_names),
        file_stats=tuple(copied_stats),
        debug_capture_failure=debug_failure,
    )


def write_playset_template(
    directory: Path, *, captured_at: str, members: tuple[PlaysetMember, ...],
    debug_path: Path | None = None,
) -> PlaysetTemplate:
    """Hash each protected log once and publish its complete UTF-8 template."""
    directory = Path(directory)
    template = PlaysetTemplate(
        error_log_sha256=hash_file(directory / "error.log"),
        debug_log_sha256=hash_file(debug_path if debug_path is not None else directory / "debug.log"),
        captured_at=captured_at,
        members=members,
    )
    temporary = directory / f".{PLAYSET_FILENAME}.tmp"
    with temporary.open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(json.dumps(template.to_dict(), ensure_ascii=False, indent=2) + "\n")
        stream.flush()
        os.fsync(stream.fileno())
    temporary.replace(directory / PLAYSET_FILENAME)
    return template


def protect_manual_log(
    error_log: Path, captures_root: Path, *, roots: dict[str, Path]
) -> Path:
    """Protect an explicit error log and its sibling debug/playset evidence.

    Reuse the ordinary stable-copy and playset producer boundaries. Missing or
    unusable secondary evidence never discards the independently useful error
    log, but its failure is retained in capture metadata for ingestion to report.
    """
    from .playset import extract_playset

    source = Path(error_log)
    if source.is_symlink() or not source.is_file() or source.stat().st_size == 0:
        raise InvalidCaptureInput('manual error log must be a nonempty regular file')
    root = Path(captures_root).resolve()
    root.mkdir(parents=True, exist_ok=True)
    stage = _make_inheriting_staging_directory(root, '.copying-')
    now = datetime.now(timezone.utc)
    name = now.strftime('%Y%m%dT%H%M%S.%fZ') + '-' + stage.name.removeprefix('.copying-')
    metadata = dict(schema_version=1, capture_id=name, captured_at=now.isoformat(),
                    trigger='manual_ingest', manual_input=str(source))
    try:
        error_stat = _copy_stable_without_hash(source, stage / 'error.log')
        debug_source = source.with_name('debug.log')
        partial = stage / '.debug.log.incomplete'
        try:
            if debug_source == source or debug_source.is_symlink() or not debug_source.is_file():
                raise InvalidCaptureInput('paired debug.log is missing or not a regular file')
            _copy_stable_without_hash(debug_source, partial)
            partial.rename(stage / 'debug.log')
        except (OSError, CaptureError) as exc:
            metadata['debug_capture_failure'] = dict(error_type=type(exc).__name__,
                error=str(exc), source_file=str(debug_source),
                partial_file=partial.name if partial.exists() else None)
        # Reject a pair if the first source changed while copying the second.
        after = source.stat()
        if (error_stat.st_size, error_stat.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
            raise UnstableCapture('manual error log changed while protecting its paired logs')
        if (stage / 'debug.log').exists():
            warnings = []
            try:
                members = extract_playset(stage / 'debug.log', roots=roots,
                                          on_warning=warnings.append)
                if any(w.get('reason_code') == 'no_mount_emissions' for w in warnings):
                    raise InvalidCaptureInput('paired debug.log contains no VFS mount emissions')
                write_playset_template(stage, captured_at=metadata['captured_at'], members=members)
            except Exception as exc:
                metadata['playset_capture_failure'] = dict(error_type=type(exc).__name__,
                                                            error=str(exc))
            if warnings:
                metadata['playset_metadata_warnings'] = warnings
        (stage / CAPTURE_METADATA_NAME).write_text(
            json.dumps(metadata, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        stage.rename(root / name)
        return root / name
    except Exception as exc:
        setattr(exc, 'capture_directory', stage)
        raise


def hash_file(path: Path) -> str:
    """Return the lowercase SHA-256 digest of exact file bytes."""
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def _stable_identity(path: Path) -> FileIdentity:
    before = path.stat()
    digest = hash_file(path)
    after = path.stat()
    if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
        raise UnstableCapture(f"source changed while hashing: {path.name}")
    return FileIdentity(
        bytes=after.st_size,
        mtime_ns=after.st_mtime_ns,
        sha256=digest,
    )


def _copy_exact(src: Path, dst: Path) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    with src.open("rb") as source, dst.open("xb") as target:
        shutil.copyfileobj(source, target, length=1024 * 1024)
        target.flush()
        os.fsync(target.fileno())
    shutil.copystat(src, dst, follow_symlinks=False)


def _copy_stable_without_hash(src: Path, dst: Path) -> os.stat_result:
    """Fsync a stable copy and return its validated source stat, not the copy's."""
    before = src.stat()
    _copy_exact(src, dst)
    after = src.stat()
    copied = dst.stat()
    if (
        (before.st_size, before.st_mtime_ns)
        != (after.st_size, after.st_mtime_ns)
        or copied.st_size != after.st_size
    ):
        raise UnstableCapture(f"source changed while copying: {src.name}")
    return after


def read_capture_metadata(directory: Path) -> dict[str, Any] | None:
    """Return session metadata embedded in a current archive manifest."""
    payload, _ = _load_manifest(Path(directory))
    metadata = payload.get("capture_metadata")
    return dict(metadata) if isinstance(metadata, dict) else None


def _load_manifest(directory: Path) -> tuple[dict[str, Any], str]:
    path = directory / MANIFEST_NAME
    try:
        raw = path.read_bytes()
        payload = json.loads(raw.decode("utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise ArchiveIntegrityError(f"invalid capture manifest: {path}") from exc
    if not isinstance(payload, dict):
        raise ArchiveIntegrityError(f"capture manifest is not an object: {path}")
    return payload, hashlib.sha256(raw).hexdigest()


def selected_pending_path(dest_root: Path, pending_name: str) -> Path:
    """Resolve one exact direct child of ``pending`` without path traversal."""
    if (
        not pending_name
        or pending_name.startswith(".")
        or Path(pending_name).name != pending_name
        or "/" in pending_name
        or "\\" in pending_name
    ):
        raise ArchiveIntegrityError(
            "pending capture selection must be one non-hidden directory name"
        )
    directory = Path(dest_root).resolve() / "pending" / pending_name
    if directory.is_symlink() or not directory.is_dir():
        raise ArchiveIntegrityError(
            f"selected pending capture does not exist: {pending_name}"
        )
    return directory
