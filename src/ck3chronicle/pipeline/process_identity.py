"""Windows worker identity and retained handles for runtime control.

No process discovery, launch, termination, configuration or storage access.
Creation timestamps use integer Unix nanoseconds, not floating-point seconds.
"""
from contextlib import contextmanager
import ctypes
from ctypes import wintypes
import os


class _JobBasicLimits(ctypes.Structure):
    _fields_ = [('process_time', ctypes.c_longlong), ('job_time', ctypes.c_longlong),
                ('flags', wintypes.DWORD), ('min_working_set', ctypes.c_size_t),
                ('max_working_set', ctypes.c_size_t), ('active_processes', wintypes.DWORD),
                ('affinity', ctypes.c_size_t), ('priority', wintypes.DWORD),
                ('scheduling', wintypes.DWORD)]


class _JobExtendedLimits(ctypes.Structure):
    _fields_ = [('basic', _JobBasicLimits), ('io_counters', ctypes.c_ulonglong * 6),
                ('process_memory', ctypes.c_size_t), ('job_memory', ctypes.c_size_t),
                ('peak_process_memory', ctypes.c_size_t), ('peak_job_memory', ctypes.c_size_t)]


def _kernel():
    kernel = ctypes.WinDLL('kernel32', use_last_error=True)
    signatures = {
        'OpenProcess': ([wintypes.DWORD, wintypes.BOOL, wintypes.DWORD], wintypes.HANDLE),
        'CloseHandle': ([wintypes.HANDLE], wintypes.BOOL),
        'GetProcessTimes': ([wintypes.HANDLE] + [ctypes.POINTER(wintypes.FILETIME)] * 4, wintypes.BOOL),
        'QueryFullProcessImageNameW': ([wintypes.HANDLE, wintypes.DWORD, wintypes.LPWSTR,
                                       ctypes.POINTER(wintypes.DWORD)], wintypes.BOOL),
        'ProcessIdToSessionId': ([wintypes.DWORD, ctypes.POINTER(wintypes.DWORD)], wintypes.BOOL),
        'IsProcessInJob': ([wintypes.HANDLE, wintypes.HANDLE, ctypes.POINTER(wintypes.BOOL)], wintypes.BOOL),
        'WaitForSingleObject': ([wintypes.HANDLE, wintypes.DWORD], wintypes.DWORD),
    }
    for name, (arguments, result) in signatures.items():
        function = getattr(kernel, name)
        function.argtypes, function.restype = arguments, result
    return kernel


def _created(kernel, handle):
    times = [wintypes.FILETIME() for _ in range(4)]
    if not kernel.GetProcessTimes(handle, *(ctypes.byref(value) for value in times)):
        raise ctypes.WinError(ctypes.get_last_error())
    ticks = times[0].dwHighDateTime << 32 | times[0].dwLowDateTime
    return (ticks - 116444736000000000) * 100


@contextmanager
def bound_process(pid, created_unix_ns):
    """Hold the exact worker for exit confirmation; reject a reused PID."""
    kernel = _kernel()
    handle = kernel.OpenProcess(0x1000 | 0x100000, False, pid)
    if not handle:
        raise ctypes.WinError(ctypes.get_last_error())
    try:
        if _created(kernel, handle) != created_unix_ns:
            raise ProcessLookupError('worker PID now belongs to a different process')
        yield kernel, handle
    finally:
        kernel.CloseHandle(handle)


def current_process_identity():
    """Describe the actual calling worker, retaining unavailable OS fields."""
    pid = os.getpid()
    result = dict(pid=pid, created_unix_ns=None, executable=None,
                  session_id=None, in_job=None, immediate_job_limit_flags=None, unavailable={})
    kernel = _kernel()
    handle = kernel.OpenProcess(0x1000, False, pid)
    if not handle:
        result['unavailable']['process'] = str(ctypes.WinError(ctypes.get_last_error()))
        return result
    try:
        try:
            result['created_unix_ns'] = _created(kernel, handle)
        except OSError as exc:
            result['unavailable']['created_unix_ns'] = str(exc)
        size = wintypes.DWORD(32768)
        name = ctypes.create_unicode_buffer(size.value)
        if kernel.QueryFullProcessImageNameW(handle, 0, name, ctypes.byref(size)):
            result['executable'] = name.value
        else:
            result['unavailable']['executable'] = str(ctypes.WinError(ctypes.get_last_error()))
        session = wintypes.DWORD()
        if kernel.ProcessIdToSessionId(pid, ctypes.byref(session)):
            result['session_id'] = session.value
        else:
            result['unavailable']['session_id'] = str(ctypes.WinError(ctypes.get_last_error()))
        in_job = wintypes.BOOL()
        if kernel.IsProcessInJob(handle, None, ctypes.byref(in_job)):
            result['in_job'] = bool(in_job.value)
        else:
            result['unavailable']['in_job'] = str(ctypes.WinError(ctypes.get_last_error()))
        if result['in_job']:
            query = kernel.QueryInformationJobObject
            query.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p,
                              wintypes.DWORD, ctypes.c_void_p]
            query.restype = wintypes.BOOL
            limits = _JobExtendedLimits()
            if query(None, 9, ctypes.byref(limits), ctypes.sizeof(limits), None):
                result['immediate_job_limit_flags'] = limits.basic.flags
            else:
                result['unavailable']['immediate_job_limit_flags'] = str(ctypes.WinError(ctypes.get_last_error()))
        result['unavailable']['ancestor_job_limits'] = 'ancestor job handles are not available'
        return result
    finally:
        kernel.CloseHandle(handle)
