"""Clients of the designated local database handler (Windows named pipe).

Only JSON data crosses the pipe. Request references and results live in memory;
connecting to a replacement handler never resubmits an earlier request.
"""
from contextlib import contextmanager
from dataclasses import asdict, dataclass, is_dataclass
from datetime import datetime, timezone
import hashlib
import json
from multiprocessing.connection import Client
import os
from pathlib import Path
import subprocess
import sys
import threading
import time

from ..runtime_logging import (open_bootstrap_log, bootstrap_log_path,
                               context_fields, event, get_logger)

ENQUEUED = 'ENQUEUED'
COMPLETED = 'COMPLETED'
NOT_COMPLETED = 'NOT_COMPLETED'

# Complete, defined repository operations. No SQL, connection or cursor API.
READ_OPERATIONS = frozenset({
    'metadata', 'find_run_by_log_hash', 'get_run', 'list_runs', 'latest_run',
    'read_diagnostics', 'read_playset', 'read_review_metadata',
    'resolve_review_reference',
})
OPERATIONS = READ_OPERATIONS | {'ingest', 'complete_run_playset'}


class HandlerUnavailableError(RuntimeError):
    """Admission did not occur; retain the non-starting observation for callers."""
    def __init__(self, observation, *, access='control'):
        self.observation = observation
        self.state = observation['state']
        self.access = access
        self.details = observation.get('error_details') or {}
        self.winerror = self.details.get('winerror')
        if access == 'reporting':
            action = ('ask the runtime owner to check the configured reporting endpoint '
                      'and user authorization; do not start a replacement handler')
            if os.name == 'nt' and self.state in ('absent', 'inaccessible'):
                from .reporting_transport import reporting_access_guidance
                try:
                    action = reporting_access_guidance()
                except (OSError, ValueError, RuntimeError):
                    pass  # Keep the original pipe error if token/config lookup also fails.
        elif self.state == 'absent':
            action = 'start the configured handler-serve independently and confirm ready'
        elif self.state == 'inaccessible':
            action = ('access denied; check the client account and authorized endpoint access '
                      'with the runtime owner; do not start a replacement handler')
        else:
            action = ('handler presence/readiness is uncertain; inspect the existing runtime '
                      'before taking lifecycle action; do not start a replacement handler')
        reason = observation.get('error') or 'no OS reason available'
        label = 'reporting' if access == 'reporting' else 'external'
        if access == 'reporting' and observation.get('address'):
            reason = f"{reason} ({observation['address']})"
        super().__init__(f'{label} handler {self.state}: {reason}; {action}; request not submitted')


@dataclass(frozen=True)
class RequestRef:
    instance: str
    request_id: str
    enqueued_at: str


@dataclass(frozen=True)
class RequestResult:
    status: str
    value: object = None
    error: str | None = None
    exception_class: str | None = None
    details: dict | None = None


def _json_default(value):
    if isinstance(value, Path):
        return str(value)
    if is_dataclass(value):
        return asdict(value)
    raise TypeError(f'not JSON request data: {type(value).__name__}')


def _send(connection, value):
    connection.send_bytes(json.dumps(value, default=_json_default).encode('utf-8'))


def _receive(connection):
    return json.loads(connection.recv_bytes())


def _identity(database):
    if os.name != 'nt':
        raise OSError('the shared database handler requires Windows named pipes')
    path = os.path.normcase(str(Path(database).resolve()))
    return hashlib.sha256(path.encode('utf-8')).hexdigest()


def _address(database):
    return r'\\.\pipe\ck3chronicle-database-' + _identity(database)


@contextmanager
def _startup_lock(database, timeout=None):
    """Serialize launch checks only; callers never host the handler or SQLite."""
    import ctypes
    from ctypes import wintypes
    kernel = ctypes.WinDLL('kernel32', use_last_error=True)
    kernel.CreateMutexW.argtypes = [ctypes.c_void_p, wintypes.BOOL, wintypes.LPCWSTR]
    kernel.CreateMutexW.restype = wintypes.HANDLE
    kernel.WaitForSingleObject.argtypes = [wintypes.HANDLE, wintypes.DWORD]
    kernel.ReleaseMutex.argtypes = [wintypes.HANDLE]
    kernel.CloseHandle.argtypes = [wintypes.HANDLE]
    handle = kernel.CreateMutexW(None, False, 'Local\\ck3chronicle-start-' + _identity(database))
    if not handle:
        raise ctypes.WinError(ctypes.get_last_error())
    try:
        acquired = kernel.WaitForSingleObject(handle, 0xFFFFFFFF if timeout is None
                                             else max(1, min(0xFFFFFFFE, int(timeout * 1000))))
        if acquired == 0x102:
            raise TimeoutError('handler launch/control lock deadline expired')
        if acquired not in (0, 0x80):  # acquired or abandoned by an exited launcher
            raise ctypes.WinError(ctypes.get_last_error())
        try:
            yield
        finally:
            kernel.ReleaseMutex(handle)
    finally:
        kernel.CloseHandle(handle)


class HandlerClient:
    """A lightweight client, never an owner of database resources.

    Default on-demand submit starts the dedicated host if absent. External and
    explicitly selected reporting access never start a host.
    wait returns a RequestResult; result raises TimeoutError only for a caller
    timeout, otherwise returns the same terminal envelope, including failures.
    Lookup of an unavailable/evicted result raises LookupError, not a request state.
    """
    def __init__(self, database: Path, *, access='control'):
        if access not in ('control', 'reporting'):
            raise ValueError('handler access must be control or reporting')
        self.database = Path(database).resolve()
        self.access = access
        self.address = _address(self.database) + ('-reporting' if access == 'reporting' else '')

    def _rpc(self, command, **arguments):
        if command in ('hello', 'submit'):
            from .runtime_identity import runtime_identity
            arguments['runtime_identity'] = runtime_identity()
        if self.access == 'reporting':
            from .reporting_transport import connect
            connection = connect(self.address)
        else:
            connection = Client(self.address, family='AF_PIPE')
        with connection:
            _send(connection, dict(command=command, **arguments))
            reply = _receive(connection)
        if 'admission_error' in reply:
            raise RuntimeError(reply['admission_error'])
        if 'result_unavailable' in reply:
            raise LookupError(reply['result_unavailable'])
        if command == 'hello' and reply.get('runtime_identity') != arguments['runtime_identity']:
            raise RuntimeError('handler application/configuration differs; stop observation and run runtime-stop before retrying')
        return reply

    def inspect(self, timeout=2.0, *, expected_instance=None):
        """Bounded observation only: never launch, configure or open storage."""
        from .control_transport import deadline_after, exchange
        deadline = deadline_after(timeout)
        observation = dict(protocol_version=1, database=str(self.database),
            observed_at=datetime.now(timezone.utc).isoformat(), handler=None, error=None)
        if self.access == 'reporting':
            observation['address'] = self.address
        def failed(state, exc):
            observation.update(state=state, error=str(exc), error_details={
                'exception_class': type(exc).__name__,
                'winerror': getattr(exc, 'winerror', None),
                'errno': getattr(exc, 'errno', None),
                'stage': getattr(exc, 'runtime_control_stage', None),
            })
        try:
            mask = None
            if self.access == 'reporting':
                from .reporting_transport import CLIENT_ACCESS
                mask = CLIENT_ACCESS
            reply = exchange(self.address, {'command': 'inspect'}, deadline, access_mask=mask)
            if 'admission_error' in reply:
                observation.update(state='unavailable', error=reply['admission_error'])
            else:
                observation.update(state='stale' if expected_instance is not None and
                    reply.get('instance') != expected_instance else 'present', handler=reply)
        except TimeoutError as exc:
            failed('unresponsive', exc)
        except PermissionError as exc:
            failed('inaccessible', exc)
        except (OSError, EOFError, ValueError) as exc:
            failed('absent' if getattr(exc, 'winerror', None) == 2 else 'unavailable', exc)
        return observation

    def probe(self):
        """Existing identity or None for absent; uncertainty is never absence."""
        observation = self.inspect()
        if observation['state'] == 'absent':
            return None
        if observation['state'] != 'present':
            raise RuntimeError(f"handler {observation['state']}: {observation['error']}")
        return observation['handler']

    def _ensure_started(self):
        from ..config import handler_launch_mode
        if self.access == 'reporting' or handler_launch_mode() == 'external':
            # Explicit hosting preserves the chosen OS lifetime. In particular,
            # never replace a stopped external host with a Watcher-owned child.
            from .runtime_identity import runtime_identity
            observation = self.inspect()
            if observation['state'] != 'present':
                raise HandlerUnavailableError(observation, access=self.access)
            handler = observation['handler']
            if handler.get('runtime_identity') != runtime_identity():
                raise RuntimeError('external handler application/configuration differs; explicit maintenance required')
            if handler.get('state') != 'ready':
                raise RuntimeError(f"external handler is {handler.get('state', 'unknown')}; request not submitted")
            return handler
        with _startup_lock(self.database):
            try:
                return self._rpc('hello')
            except (OSError, EOFError):
                pass
            # The same module hosts every instance. The launching caller does no
            # preparation or database work and is free to exit after admission.
            with open_bootstrap_log(self.database) as bootstrap:
                from ..config import default_config_path
                process = subprocess.Popen(
                    [sys.executable, '-I', '-B', '-X', 'utf8', '-m', 'ck3chronicle.pipeline.database_handler',
                     str(self.database), '--config', str(default_config_path())], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                    stderr=bootstrap, creationflags=subprocess.CREATE_NO_WINDOW)
            # Reap the launcher handle if this client remains alive. This does
            # not tie the dedicated process lifetime to the launching client.
            threading.Thread(target=process.wait, name='handler-launcher', daemon=True).start()
            deadline = time.monotonic() + 30
            while True:
                try:
                    return self._rpc('hello')
                except (OSError, EOFError):
                    if process.poll() is not None:
                        raise RuntimeError(f'database handler could not start for {self.database}; '
                                           f'see {bootstrap_log_path(self.database)}')
                    if time.monotonic() >= deadline:
                        raise TimeoutError('database handler startup did not respond')
                    time.sleep(.05)

    def submit(self, operation: str, arguments: dict | None = None) -> RequestRef:
        if self.access == 'reporting' and operation not in READ_OPERATIONS:
            raise PermissionError('reporting access permits only stored-record read operations')
        if operation not in OPERATIONS:
            raise ValueError(f'unsupported database operation: {operation}')
        arguments = dict(arguments or {})
        if operation in {'ingest', 'complete_run_playset'}:
            for key in ('capture_directory', 'error_log', 'captures_root'):
                if arguments.get(key) is not None:
                    arguments[key] = str(Path(arguments[key]).absolute())
        self._ensure_started()
        ref = RequestRef(**self._rpc('submit', operation=operation, arguments=arguments))
        if context_fields().get('foreground_invocation'):
            event(get_logger('request_client'), 'request_accepted',
                  request_id=ref.request_id, handler_instance=ref.instance,
                  enqueued_at=ref.enqueued_at, operation=operation,
                  database=str(self.database))
        return ref

    def wait(self, ref: RequestRef, timeout: float | None = None) -> RequestResult:
        if timeout is not None and timeout < 0:
            raise ValueError('timeout must be nonnegative')
        try:
            return RequestResult(**self._rpc('wait', ref=ref, timeout=timeout))
        except (OSError, EOFError) as exc:
            return RequestResult(NOT_COMPLETED, error=f'handler terminated or unavailable: {exc}',
                                 exception_class=type(exc).__name__)

    def status(self, ref: RequestRef) -> str:
        return self.wait(ref, timeout=0).status

    def result(self, ref: RequestRef, timeout: float | None = None) -> RequestResult:
        outcome = self.wait(ref, timeout)
        if outcome.status == ENQUEUED:
            raise TimeoutError('request remains ENQUEUED')
        return outcome

    def shutdown(self, timeout=30.0):
        """Stop the bound handler only; await actual worker exit, never force kill."""
        if self.access == 'reporting':
            raise PermissionError('reporting access cannot stop the handler')
        from .control_transport import deadline_after, exchange, remaining
        from .process_identity import bound_process
        deadline = deadline_after(timeout)
        with _startup_lock(self.database, timeout=remaining(deadline)):
            observation = self.inspect(timeout=remaining(deadline))
            if observation['state'] == 'absent':
                return dict(protocol_version=1, state='absent', handler=None)
            if observation['state'] != 'present':
                raise RuntimeError(f"handler stop not confirmed: {observation['state']}: {observation['error']}")
            handler = observation['handler']
            process = handler.get('process', {})
            if process.get('created_unix_ns') is None:
                raise RuntimeError('handler lacks creation-time identity; use its installed version for shutdown')
            with bound_process(process['pid'], process['created_unix_ns']) as (kernel, handle):
                reply = exchange(self.address, dict(command='shutdown', instance=handler['instance']), deadline)
                if 'admission_error' in reply:
                    raise RuntimeError(reply['admission_error'])
                result = kernel.WaitForSingleObject(handle, max(1, int(remaining(deadline) * 1000)))
                if result == 0x102:
                    raise TimeoutError('handler acknowledged but worker exit is not confirmed; no force kill')
                if result != 0:
                    raise OSError(f'handler exit wait failed: {result}')
            return dict(protocol_version=1, state='stopped', handler=handler)
