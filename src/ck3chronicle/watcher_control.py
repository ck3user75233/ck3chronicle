"""Instance-bound Watcher/observer control; no launch, database or force kill.

The owning process holds its lease before publishing one replaceable state file.
A unique Windows event belongs to that process lifetime. Readers retain a kernel
handle bound to creation time before signaling it, so stale files cannot stop a
replacement. Configuration is selected by the application before these calls.
"""
import ctypes
from ctypes import wintypes
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import threading
import time
import uuid

from . import config
from .pipeline.control_transport import deadline_after, remaining
from .pipeline.process_identity import bound_process, current_process_identity
from .pipeline.runtime_identity import runtime_identity
from .runtime_logging import event, get_logger
from .watcher import EventJournal


def utc_now():
    return datetime.now(timezone.utc).isoformat()


def state_path(component):
    if component not in ('watcher', 'exit_observer'):
        raise ValueError('unsupported controlled component')
    return config.ROOT_CK3CHRONICLE.resolve() / 'watch' / f'{component}-state.json'


def _event_name(component, instance):
    # Validate before opening any OS object named by a disk record.
    return f'Local\\ck3chronicle-{component}-stop-{uuid.UUID(instance).hex}'


def _completion_name(component, instance):
    return _event_name(component, instance) + '-cleanup-complete'


def _events():
    kernel = ctypes.WinDLL('kernel32', use_last_error=True)
    for name, args, result in (
        ('CreateEventW', [ctypes.c_void_p, wintypes.BOOL, wintypes.BOOL, wintypes.LPCWSTR], wintypes.HANDLE),
        ('OpenEventW', [wintypes.DWORD, wintypes.BOOL, wintypes.LPCWSTR], wintypes.HANDLE),
        ('SetEvent', [wintypes.HANDLE], wintypes.BOOL),
        ('WaitForSingleObject', [wintypes.HANDLE, wintypes.DWORD], wintypes.DWORD),
        ('CloseHandle', [wintypes.HANDLE], wintypes.BOOL),
    ):
        function = getattr(kernel, name)
        function.argtypes, function.restype = args, result
    return kernel


def exit_code(kernel, handle):
    function = kernel.GetExitCodeProcess
    function.argtypes = [wintypes.HANDLE, ctypes.POINTER(wintypes.DWORD)]
    function.restype = wintypes.BOOL
    code = wintypes.DWORD()
    if not function(handle, ctypes.byref(code)):
        raise ctypes.WinError(ctypes.get_last_error())
    return code.value


def verify_image(kernel, handle, identity):
    """Creation binding is necessary but also retain/compare the worker image."""
    size = wintypes.DWORD(32768)
    value = ctypes.create_unicode_buffer(size.value)
    if not kernel.QueryFullProcessImageNameW(handle, 0, value, ctypes.byref(size)):
        raise ctypes.WinError(ctypes.get_last_error())
    if os.path.normcase(value.value) != os.path.normcase(identity['executable']):
        raise ProcessLookupError('bound worker executable differs from published identity')


def _read(component):
    # Bound status/control input; never read arbitrary-sized journals here.
    # Windows readers must share deletion so atomic replacement cannot fail just
    # because status/observer/stop is reading the prior version.
    import msvcrt
    kernel = _events()
    kernel.CreateFileW.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD,
        ctypes.c_void_p, wintypes.DWORD, wintypes.DWORD, wintypes.HANDLE]
    kernel.CreateFileW.restype = wintypes.HANDLE
    handle = kernel.CreateFileW(str(state_path(component)), 0x80000000, 7, None, 3, 0x80, None)
    if handle == wintypes.HANDLE(-1).value:
        raise ctypes.WinError(ctypes.get_last_error())
    try:
        descriptor = msvcrt.open_osfhandle(handle, os.O_RDONLY | os.O_BINARY)
    except BaseException:
        kernel.CloseHandle(handle)
        raise
    with os.fdopen(descriptor, 'rb') as stream:
        data = stream.read(65537)
    if len(data) > 65536:
        raise ValueError('component state exceeds control envelope limit')
    worker = json.loads(data)
    if (worker['component'] != component or worker['protocol_version'] != 1
            or Path(worker['runtime_root']).resolve() != config.ROOT_CK3CHRONICLE.resolve()
            or os.path.normcase(worker['runtime_identity']['config']) !=
               os.path.normcase(str(config.default_config_path()))):
        raise ValueError('component state belongs to another configuration/runtime')
    process = worker['process']
    if (type(process['pid']) is not int or type(process['created_unix_ns']) is not int
            or not process['executable']):
        raise ValueError('component lacks complete worker identity')
    _event_name(component, worker['instance'])
    return worker


def _envelope(component):
    return dict(protocol_version=1, component=component, observed_at=utc_now(),
                runtime_root=str(config.ROOT_CK3CHRONICLE.resolve()), worker=None, error=None)


def component_status(component, timeout=2.0, *, expected_instance=None):
    deadline_after(timeout)  # Validate; status has no IPC wait or launch.
    observation = _envelope(component)
    try:
        worker = _read(component)
        observation['worker'] = worker
        observation['configuration_matches'] = (worker['runtime_identity']['config_sha256'] ==
                                                runtime_identity()['config_sha256'])
        if not observation['configuration_matches']:
            observation.update(state='stale', error='worker configuration differs from caller selection')
            return observation
        if expected_instance is not None and worker['instance'] != expected_instance:
            observation['state'] = 'stale'
            return observation
        process = worker['process']
        with bound_process(process['pid'], process['created_unix_ns']) as (kernel, handle):
            verify_image(kernel, handle, process)
            result = kernel.WaitForSingleObject(handle, 0)
            if result not in (0, 0x102):
                raise OSError(f'worker status wait failed: {result}')
            observation['state'] = 'present' if result == 0x102 else 'stale'
    except FileNotFoundError:
        observation['state'] = 'absent'
    except PermissionError as exc:
        observation.update(state='inaccessible', error=str(exc))
    except ProcessLookupError as exc:
        observation.update(state='stale', error=str(exc))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        observation.update(state='stale' if getattr(exc, 'winerror', None) == 87
                           else 'unavailable', error=str(exc))
    return observation


def component_stop(component, timeout=30.0, *, expected_instance=None):
    deadline = deadline_after(timeout)
    result = component_status(component, remaining(deadline), expected_instance=expected_instance)
    result.update(request_accepted=False, exit_confirmed=False, exit_code=None,
                  cleanup_confirmed=False, cleanup_source=None,
                  final_status_published=False)
    if result['state'] != 'present':
        return result
    worker = result['worker']
    process = worker['process']
    completion = None
    events = _events()
    try:
        with bound_process(process['pid'], process['created_unix_ns']) as (kernel, handle):
            verify_image(kernel, handle, process)
            if worker.get('control_version', 1) >= 2:
                # Hold the instance's acknowledgement object through process exit.
                # SYNCHRONIZE permits observation only, never signalling cleanup.
                completion = events.OpenEventW(0x100000, False,
                                              _completion_name(component, worker['instance']))
                if not completion:
                    raise ctypes.WinError(ctypes.get_last_error())
            signal = events.OpenEventW(0x0002, False, _event_name(component, worker['instance']))
            if not signal:
                raise ctypes.WinError(ctypes.get_last_error())
            try:
                if not events.SetEvent(signal):
                    raise ctypes.WinError(ctypes.get_last_error())
                # Signal delivery is not loop acknowledgement or process exit.
                result['request_signalled'] = True
            finally:
                events.CloseHandle(signal)
            while True:
                try:
                    latest = _read(component)
                    if latest['instance'] == worker['instance']:
                        result['worker'] = latest
                        result['request_accepted'] = bool(latest.get('stop_requested'))
                except (OSError, ValueError, KeyError, TypeError):
                    pass  # Keep last observation; process handle is exit authority.
                waited = kernel.WaitForSingleObject(handle, max(1, min(100, int(remaining(deadline) * 1000))))
                if waited == 0:
                    code = exit_code(kernel, handle)
                    try:
                        latest = _read(component)
                        if latest['instance'] == worker['instance']:
                            result['worker'] = latest
                            result['request_accepted'] = bool(latest.get('stop_requested'))
                    except (OSError, ValueError, KeyError, TypeError):
                        pass
                    result.update(exit_confirmed=True, exit_code=code,
                                  final_status_published=result['worker']['state'] == 'stopped')
                    if completion:
                        completed = events.WaitForSingleObject(completion, 0)
                        if completed not in (0, 0x102):
                            raise ctypes.WinError(ctypes.get_last_error())
                        result.update(cleanup_confirmed=completed == 0,
                                      cleanup_source='instance_event')
                    else:
                        result.update(cleanup_confirmed=(result['request_accepted']
                                      and result['final_status_published']),
                                      cleanup_source='legacy_status_file')
                    result['state'] = ('stopped' if code == 0 and result['cleanup_confirmed'] else 'failed')
                    if result['state'] == 'stopped' and not result['final_status_published']:
                        result['status_warning'] = 'cleanup and process exit confirmed; final status file not observed'
                    break
                if waited != 0x102:
                    raise OSError(f'worker exit wait failed: {waited}')
    except TimeoutError as exc:
        result.update(state='timeout', error=str(exc))
    except PermissionError as exc:
        result.update(state='inaccessible', error=str(exc))
    except ProcessLookupError as exc:
        result.update(state='stale', error=str(exc))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        result.update(state='unavailable', error=str(exc))
    finally:
        if completion:
            events.CloseHandle(completion)
    result['observed_at'] = utc_now()
    return result


def status(timeout=2.0, *, expected_instance=None):
    return component_status('watcher', timeout, expected_instance=expected_instance)


def stop(timeout=30.0, *, expected_instance=None):
    return component_stop('watcher', timeout, expected_instance=expected_instance)


class ControlHost:
    """Owned inside the component lease; status is evidence, not a second lease."""
    def __init__(self, component, diagnostics):
        self.component, self.diagnostics = component, diagnostics
        self.kernel = _events()
        self.handle = None
        self.completion_handle = None
        self.lock = threading.RLock()
        self.published = False
        self.publication_error = None
        self.record = dict(protocol_version=1, control_version=2, component=component, instance=uuid.uuid4().hex,
            process=current_process_identity(), runtime_identity=runtime_identity(),
            runtime_root=str(config.ROOT_CK3CHRONICLE.resolve()), state='starting',
            started_at=utc_now(), updated_at=utc_now(), progress={}, stop_requested=False)

    def __enter__(self):
        process = self.record['process']
        if process['created_unix_ns'] is None or process['executable'] is None:
            raise RuntimeError('cannot publish control without complete worker identity')
        self.handle = self.kernel.CreateEventW(None, True, False,
            _event_name(self.component, self.record['instance']))
        if not self.handle:
            raise ctypes.WinError(ctypes.get_last_error())
        try:
            self.completion_handle = self.kernel.CreateEventW(None, True, False,
                _completion_name(self.component, self.record['instance']))
            if not self.completion_handle:
                raise ctypes.WinError(ctypes.get_last_error())
            self.publish()
        except BaseException:
            if self.completion_handle:
                self.kernel.CloseHandle(self.completion_handle)
                self.completion_handle = None
            self.kernel.CloseHandle(self.handle)
            self.handle = None
            raise
        return self

    def publish(self, **fields):
        with self.lock:
            self.record.update(fields, updated_at=utc_now(), diagnostics=self.diagnostics.status())
            published = self._publish_record()
            # Owning Watcher/observer calls publish(stopped) only after cleanup.
            # A status-file sharing conflict must not erase this acknowledgement.
            # The client additionally requires the bound process to exit with 0.
            if self.record['state'] == 'stopped':
                if not self.kernel.SetEvent(self.completion_handle):
                    raise ctypes.WinError(ctypes.get_last_error())
            return published

    def _publish_record(self):
        # Retry only transient Windows access/sharing errors, with a finite
        # terminal budget. Other errors retain their original handling.
        deadline = time.monotonic() + (2.0 if self.record['state'] == 'stopped' else 0.2)
        try:
            while True:
                try:
                    EventJournal._replace_json(state_path(self.component), self.record)
                    break
                except OSError as exc:
                    left = deadline - time.monotonic()
                    if getattr(exc, 'winerror', None) not in (5, 32) or left <= 0:
                        raise
                    time.sleep(min(0.025, left))
        except OSError as exc:
            # Keep capture/exit collection independent of a later status-file
            # replacement failure. The prior timestamp stays visibly old;
            # initial publication is required before claiming control exists.
            if not self.published:
                raise
            if self.publication_error is None:
                event(get_logger(self.component), 'control_status_publish_failed',
                      level='ERROR', exc_info=True, instance=self.record['instance'],
                      error=str(exc), path=str(state_path(self.component)))
            self.publication_error = str(exc)
            return False
        self.published = True
        if self.publication_error is not None:
            event(get_logger(self.component), 'control_status_publish_resumed',
                  instance=self.record['instance'], path=str(state_path(self.component)))
            self.publication_error = None
        return True

    def requested(self):
        result = self.kernel.WaitForSingleObject(self.handle, 0)
        if result not in (0, 0x102):
            raise OSError(f'control event wait failed: {result}')
        if result == 0 and not self.record['stop_requested']:
            self.publish(stop_requested=True, state='stopping')
        return result == 0

    def wait(self, seconds):
        # Wake promptly on stop even with a long configured poll interval.
        result = self.kernel.WaitForSingleObject(self.handle, max(1, min(0xFFFFFFFE, int(seconds * 1000))))
        if result not in (0, 0x102):
            raise OSError(f'control event wait failed: {result}')

    def __exit__(self, exc_type, exc, tb):
        try:
            self.diagnostics.pause_snapshots()
            if exc is not None:
                self.publish(state='failed', error=f'{type(exc).__name__}: {exc}')
        finally:
            if self.completion_handle:
                self.kernel.CloseHandle(self.completion_handle)
                self.completion_handle = None
            self.kernel.CloseHandle(self.handle)
            self.handle = None
