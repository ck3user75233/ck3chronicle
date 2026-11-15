"""The sole owner of runtime JSONL configuration, paths and event conventions.

Call configure_runtime_logging once at process entry, then get_logger/event in
components. Request context is thread-local; queue boundaries copy it explicitly.
Logging is best effort after configuration and never participates in Run success.
"""
from contextlib import contextmanager
from contextvars import ContextVar
from datetime import datetime, timezone
import logging
from logging.handlers import RotatingFileHandler
import os
from pathlib import Path
import sys
import threading
import faulthandler
import traceback

CHECKPOINT_INTERVAL_SECONDS = 5.0

_context = ContextVar('runtime_log_fields', default={})
_root = logging.getLogger('ck3chronicle.runtime')
_root.propagate = False
_root.addHandler(logging.NullHandler())


def runtime_log_path(*, database=None, runtime_root=None, startup_pid=None):
    if database is not None:
        database = Path(database).resolve()
        return database.parent / 'logging' / database.name / 'handler.jsonl'
    name = 'events-watcher.jsonl' if startup_pid is None else f'events-startup-{startup_pid}.jsonl'
    return Path(runtime_root) / 'watch' / name


def invocation_log_path(log_dir, component, invocation_id) -> Path:
    return Path(log_dir) / f'{component}-{invocation_id}.jsonl'


def bootstrap_log_path(database):
    return runtime_log_path(database=database).with_name('handler-bootstrap.log')


def open_bootstrap_log(database):
    """Latest launch stderr; launcher serializes this with the existing mutex."""
    path = bootstrap_log_path(database)
    path.parent.mkdir(parents=True, exist_ok=True)
    if os.name == 'nt':
        # The venv launcher can outlive the pipe listener briefly. Sharing delete
        # avoids holding disposable storage hostage after graceful shutdown.
        import ctypes
        from ctypes import wintypes
        import msvcrt
        kernel = ctypes.WinDLL('kernel32', use_last_error=True)
        kernel.CreateFileW.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD,
                                      ctypes.c_void_p, wintypes.DWORD, wintypes.DWORD, wintypes.HANDLE]
        kernel.CreateFileW.restype = wintypes.HANDLE
        handle = kernel.CreateFileW(str(path), 0x40000000, 7, None, 2, 0x80, None)
        if handle == wintypes.HANDLE(-1).value:
            raise ctypes.WinError(ctypes.get_last_error())
        try:
            descriptor = msvcrt.open_osfhandle(handle, os.O_WRONLY)
        except Exception:
            kernel.CloseHandle.argtypes = [wintypes.HANDLE]
            kernel.CloseHandle(handle)
            raise
        return os.fdopen(descriptor, 'w', encoding='utf-8')
    return path.open('w', encoding='utf-8')


def default_logging_settings() -> dict:
    """Fresh settings for explicit destinations, independent of application config."""
    return dict(level='INFO', max_bytes=10 * 1024 * 1024, backup_count=5)


def _validated_settings(values):
    if not isinstance(values, dict):
        raise ValueError('logging configuration must be a table')
    defaults = default_logging_settings()
    level = values.get('level', defaults['level'])
    if level not in ('DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL'):
        raise ValueError('logging.level must be DEBUG, INFO, WARNING, ERROR or CRITICAL')
    result = dict(level=level)
    for key in ('max_bytes', 'backup_count'):
        value = values.get(key, defaults[key])
        if type(value) is not int or value <= 0:
            raise ValueError(f'logging.{key} must be a positive integer')
        result[key] = value
    return result


def logging_settings():
    from .config import ConfigurationError, load_config

    values = load_config().get('logging', {})
    try:
        return _validated_settings(values)
    except ValueError as error:
        raise ConfigurationError(str(error)) from error


class _JsonFormatter(logging.Formatter):
    def format(self, record):
        import json
        fields = dict(getattr(record, 'event_fields', {}))
        fields.update(timestamp_utc=datetime.fromtimestamp(record.created, timezone.utc).isoformat(),
                      severity=record.levelname, event=record.getMessage(),
                      component=record.name.removeprefix('ck3chronicle.runtime.'),
                      process_id=record.process, thread_name=record.threadName)
        if record.exc_info:
            fields['traceback'] = self.formatException(record.exc_info)
            fields['exception_class'] = record.exc_info[0].__name__
        return json.dumps(fields, ensure_ascii=False, default=str)


class _RuntimeFileHandler(RotatingFileHandler):
    def handleError(self, record):
        # Match logging.raiseExceptions=False, scoped to our handler rather
        # than altering other libraries. No retry or stderr flood on disk failure.
        pass


def configure_runtime_logging(*, database=None, runtime_root=None, startup_pid=None,
                              settings=None, destination=None):
    if destination is not None and any(value is not None for value in
                                       (database, runtime_root, startup_pid)):
        raise ValueError('destination cannot be combined with database/runtime_root/startup_pid')
    if settings is not None:
        selected_settings = settings
    elif destination is not None:
        selected_settings = default_logging_settings()
    else:
        selected_settings = logging_settings()
    options = _validated_settings(selected_settings)
    path = (Path(destination) if destination is not None else
            runtime_log_path(database=database, runtime_root=runtime_root, startup_pid=startup_pid))
    path.parent.mkdir(parents=True, exist_ok=True)
    handler = _RuntimeFileHandler(path, maxBytes=options['max_bytes'],
                                  backupCount=options['backup_count'], encoding='utf-8')
    handler.setFormatter(_JsonFormatter())
    _root.setLevel(options['level'])
    _root.addHandler(handler)
    return handler


def close_runtime_logging(handler):
    try:
        _root.removeHandler(handler)
    except Exception:
        pass
    try:
        handler.close()
    except Exception:
        pass


def get_logger(component):
    return logging.getLogger('ck3chronicle.runtime.' + component)


def context_fields():
    return dict(_context.get())


@contextmanager
def log_context(**fields):
    token = _context.set({**_context.get(), **fields})
    try:
        yield
    finally:
        _context.reset(token)


def event(logger, event_name, *, level='INFO', exc_info=False, **fields):
    try:
        logger.log(getattr(logging, level), event_name, exc_info=exc_info,
                   extra={'event_fields': {**_context.get(), **fields}})
    except Exception:
        # A logging failure must never replace an application outcome.
        pass


def watcher_event(logger, event_name, fields):
    """Retain the watcher adapter vocabulary and classify optional degradation."""
    optional = event_name in ('debug_capture_failed', 'playset_template_failed')
    warning = optional or 'warning' in event_name or event_name.endswith('_unavailable')
    level = 'WARNING' if warning else 'INFO'
    if not optional and (event_name.endswith('_failed') or fields.get('error')
                         and event_name == 'ingestion_not_completed'):
        level = 'ERROR'
    if event_name == 'retention_completed' and fields.get('problems'):
        level = 'WARNING'
    event(logger, event_name, level=level,
          exc_info=sys.exc_info()[0] is not None and level in ('ERROR', 'WARNING'), **fields)


def fault_log_path(component, *, database=None, runtime_root=None):
    """Diagnostic paths belong to the same owner as ordinary runtime journals."""
    if component not in ('handler', 'watcher', 'exit_observer'):
        raise ValueError('unsupported diagnostic component')
    if component == 'handler':
        if database is None:
            raise ValueError('handler diagnostics require the exact database path')
        return runtime_log_path(database=database).with_name('handler-fault.log')
    if runtime_root is None:
        raise ValueError('diagnostics require the explicit runtime root')
    return Path(runtime_root) / 'watch' / f'{component}-fault.log'


def _rotate_diagnostic(path, backups=3):
    """Called only under the component's exclusive lease/listener, before open."""
    path.parent.mkdir(parents=True, exist_ok=True)
    for number in range(backups, 0, -1):
        source = path if number == 1 else path.with_name(f'{path.name}.{number - 1}')
        target = path.with_name(f'{path.name}.{number}')
        if source.exists():
            source.replace(target)


class _ProcessDiagnostics:
    """One process-lifetime descriptor; no live rotation underneath faulthandler."""
    def __init__(self, component, path):
        self.component, self.path = component, path
        _rotate_diagnostic(path)
        self.stream = path.open('wb', buffering=0)
        self.snapshots = 0
        self.armed_size = None
        self.exceptions = 0
        self.lock = threading.Lock()
        self.thread_failure = threading.Event()
        self.stream.write((f'component={component} pid={os.getpid()} '
            f'opened_at={datetime.now(timezone.utc).isoformat()}\n').encode('utf-8'))

    def progress(self, timeout=120.0):
        """Rearm from real progress; at most three one-shot all-thread snapshots.

        Descriptor growth since arming conservatively counts a used snapshot.
        Fatal handling remains enabled at exhaustion. Pause for expected work.
        """
        import math
        if not math.isfinite(timeout) or timeout <= 0:
            raise ValueError('snapshot timeout must be positive and finite')
        self.pause_snapshots()
        if self.snapshots >= 3:
            return False
        self.armed_size = os.fstat(self.stream.fileno()).st_size
        faulthandler.dump_traceback_later(timeout, repeat=False, file=self.stream, exit=False)
        return True

    def pause_snapshots(self):
        faulthandler.cancel_dump_traceback_later()
        if self.armed_size is not None:
            if os.fstat(self.stream.fileno()).st_size > self.armed_size:
                self.snapshots += 1
            self.armed_size = None

    def exception(self, exception_type, exception, tb, thread_name):
        with self.lock:
            if self.exceptions >= 8:
                return
            self.exceptions += 1
            rendered = ''.join(traceback.format_exception(exception_type, exception, tb))
            encoded = rendered.encode('utf-8', errors='backslashreplace')
            truncated = len(encoded) > 65536
            self.stream.write((f'\nunhandled thread={thread_name}\n').encode('utf-8'))
            self.stream.write(encoded[:65536])
            if truncated:
                self.stream.write(b'\n[traceback truncated at 65536 bytes]\n')
        event(get_logger(self.component), 'unhandled_exception', level='ERROR',
              thread=thread_name, exception_class=exception_type.__name__,
              fault_path=str(self.path), traceback_truncated=truncated)

    def status(self):
        return dict(faulthandler_enabled=faulthandler.is_enabled(), fault_path=str(self.path),
                    snapshot_limit=3, snapshots_accounted=self.snapshots,
                    snapshot_armed=self.armed_size is not None,
                    thread_failure=self.thread_failure.is_set())


@contextmanager
def process_diagnostics(component, *, database=None, runtime_root=None):
    """Own fault output/hooks inside the component's exclusive lifetime lease.

    Main exceptions are preserved and re-raised. thread_failure lets the owning
    host fail/clean up instead of feigning health. Use once before starting threads.
    """
    diagnostics = _ProcessDiagnostics(component,
        fault_log_path(component, database=database, runtime_root=runtime_root))
    previous = threading.excepthook

    def thread_exception(args):
        diagnostics.thread_failure.set()
        try:
            diagnostics.exception(args.exc_type, args.exc_value, args.exc_traceback,
                                  args.thread.name if args.thread else 'unknown')
        except Exception:
            previous(args)

    try:
        faulthandler.enable(file=diagnostics.stream, all_threads=True)
        threading.excepthook = thread_exception
        yield diagnostics
    except BaseException as exc:
        if not isinstance(exc, (KeyboardInterrupt, SystemExit)):
            try:
                diagnostics.exception(type(exc), exc, exc.__traceback__, threading.current_thread().name)
            except Exception:
                pass
        raise
    finally:
        threading.excepthook = previous
        diagnostics.pause_snapshots()
        faulthandler.disable()
        diagnostics.stream.close()
