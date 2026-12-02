"""Opt-in local reporting pipe on the existing handler, with explicit user ACLs.

The control pipe is unchanged. This endpoint never grants ingestion or shutdown;
its server dispatch checks are in database_handler. No alternate database owner.
"""
from contextlib import AbstractContextManager
import ctypes
from ctypes import wintypes
from multiprocessing.connection import PipeConnection
import threading
import time

# FILE_GENERIC_READ | FILE_GENERIC_WRITE without FILE_CREATE_PIPE_INSTANCE (4).
# GENERIC_WRITE would otherwise also authorize creating server pipe instances.
CLIENT_ACCESS = 0x12019B


def _api():
    kernel = ctypes.WinDLL('kernel32', use_last_error=True)
    advapi = ctypes.WinDLL('advapi32', use_last_error=True)
    kernel.GetCurrentProcess.restype = wintypes.HANDLE
    kernel.CloseHandle.argtypes = [wintypes.HANDLE]
    kernel.LocalFree.argtypes = [ctypes.c_void_p]
    kernel.CreateNamedPipeW.argtypes = [
        wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD, wintypes.DWORD,
        wintypes.DWORD, wintypes.DWORD, wintypes.DWORD, ctypes.c_void_p]
    kernel.CreateNamedPipeW.restype = wintypes.HANDLE
    advapi.OpenProcessToken.argtypes = [
        wintypes.HANDLE, wintypes.DWORD, ctypes.POINTER(wintypes.HANDLE)]
    advapi.GetTokenInformation.argtypes = [
        wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD,
        ctypes.POINTER(wintypes.DWORD)]
    advapi.ConvertSidToStringSidW.argtypes = [
        ctypes.c_void_p, ctypes.POINTER(wintypes.LPWSTR)]
    advapi.ConvertStringSidToSidW.argtypes = [
        wintypes.LPCWSTR, ctypes.POINTER(ctypes.c_void_p)]
    advapi.LookupAccountSidW.argtypes = [
        wintypes.LPCWSTR, ctypes.c_void_p, wintypes.LPWSTR,
        ctypes.POINTER(wintypes.DWORD), wintypes.LPWSTR,
        ctypes.POINTER(wintypes.DWORD), ctypes.POINTER(wintypes.DWORD)]
    advapi.ConvertStringSecurityDescriptorToSecurityDescriptorW.argtypes = [
        wintypes.LPCWSTR, wintypes.DWORD, ctypes.POINTER(ctypes.c_void_p),
        ctypes.POINTER(wintypes.DWORD)]
    return kernel, advapi


def _user_sid(kernel, advapi):
    token = wintypes.HANDLE()
    if not advapi.OpenProcessToken(kernel.GetCurrentProcess(), 8, ctypes.byref(token)):
        raise ctypes.WinError(ctypes.get_last_error())
    try:
        size = wintypes.DWORD()
        advapi.GetTokenInformation(token, 1, None, 0, ctypes.byref(size))
        data = ctypes.create_string_buffer(size.value)
        if not advapi.GetTokenInformation(token, 1, data, len(data), ctypes.byref(size)):
            raise ctypes.WinError(ctypes.get_last_error())
        sid = ctypes.cast(data, ctypes.POINTER(ctypes.c_void_p)).contents.value
        text = wintypes.LPWSTR()
        if not advapi.ConvertSidToStringSidW(sid, ctypes.byref(text)):
            raise ctypes.WinError(ctypes.get_last_error())
        try:
            return text.value
        finally:
            kernel.LocalFree(text)
    finally:
        kernel.CloseHandle(token)


def _validate_user(sid, kernel, advapi):
    from ..config import ConfigurationError
    pointer = ctypes.c_void_p()
    if not advapi.ConvertStringSidToSidW(sid, ctypes.byref(pointer)):
        raise ConfigurationError(f'invalid reporting user SID: {sid}')
    try:
        name_size, domain_size, kind = wintypes.DWORD(), wintypes.DWORD(), wintypes.DWORD()
        advapi.LookupAccountSidW(None, pointer, None, ctypes.byref(name_size),
                                None, ctypes.byref(domain_size), ctypes.byref(kind))
        name = ctypes.create_unicode_buffer(max(1, name_size.value))
        domain = ctypes.create_unicode_buffer(max(1, domain_size.value))
        if not advapi.LookupAccountSidW(None, pointer, name, ctypes.byref(name_size),
                                       domain, ctypes.byref(domain_size), ctypes.byref(kind)):
            raise ConfigurationError(f'cannot resolve reporting user SID {sid}: '
                                     f'{ctypes.WinError(ctypes.get_last_error())}')
        if kind.value != 1:  # SidTypeUser only, never Everyone/Users/other groups
            raise ConfigurationError(f'reporting SID must identify a Windows user: {sid}')
        return domain.value, name.value
    finally:
        kernel.LocalFree(pointer)


def local_reporting_user_sid(username):
    """Resolve a user in this machine's account database at Setup time."""
    from ..config import ConfigurationError
    if not username or any(c in username for c in ('\\', '/', '@', '\0')):
        raise ConfigurationError('supply the local Windows user name without a machine or domain prefix')

    # USER_INFO_23 includes the actual account SID. A null server selects
    # the local machine, including when Setup runs as a different user.
    class UserInfo23(ctypes.Structure):
        _fields_ = [('name', wintypes.LPWSTR), ('full_name', wintypes.LPWSTR),
                    ('comment', wintypes.LPWSTR), ('flags', wintypes.DWORD),
                    ('sid', ctypes.c_void_p)]

    net = ctypes.WinDLL('netapi32')
    net.NetUserGetInfo.argtypes = [wintypes.LPCWSTR, wintypes.LPCWSTR, wintypes.DWORD,
                                   ctypes.POINTER(ctypes.POINTER(UserInfo23))]
    net.NetApiBufferFree.argtypes = [ctypes.c_void_p]
    info = ctypes.POINTER(UserInfo23)()
    status = net.NetUserGetInfo(None, username, 23, ctypes.byref(info))
    if status == 2221:  # NERR_UserNotFound
        return None
    if status:
        raise ctypes.WinError(status)
    try:
        kernel, advapi = _api()
        sid = wintypes.LPWSTR()
        if not advapi.ConvertSidToStringSidW(info.contents.sid, ctypes.byref(sid)):
            raise ctypes.WinError(ctypes.get_last_error())
        try:
            resolved = sid.value
        finally:
            kernel.LocalFree(sid)
        _validate_user(resolved, kernel, advapi)
        return resolved
    finally:
        net.NetApiBufferFree(info)


def reporting_access_guidance():
    """Describe this client's token without changing any settings or workers."""
    from .. import config
    kernel, advapi = _api()
    sid = _user_sid(kernel, advapi)
    domain, name = _validate_user(sid, kernel, advapi)
    identity = f'{domain}\\{name} ({sid})'
    if sid in config.reporting_client_sids():
        return (f'{identity} is listed in {config.default_config_path()}. Check that the managed '
                'handler is running with these saved settings and that this session can open its reporting pipe')
    if local_reporting_user_sid(name) != sid:
        return f'{identity} is not listed in the saved settings. Verify the intended local agent account'
    selected = str(config.default_config_path()).replace("'", "''")
    username = name.replace("'", "''")
    return (f'{identity} is not listed in these settings. For this intended agent, in the installation '
            'owner shell during maintenance run '
            f".\\ck3chronicle.cmd --config '{selected}' setup --reporting-user '{username}' --apply"
            ' then resume the managed workers')


class ReportingListener(AbstractContextManager):
    """Exclusive local message pipe; the handler owns its lifetime."""
    def __init__(self, address, user_sids):
        from ..config import ConfigurationError
        if not user_sids:
            raise ConfigurationError('reporting listener requires explicitly authorized user SIDs')
        self.kernel, self.advapi = _api()
        for sid in user_sids:
            _validate_user(sid, self.kernel, self.advapi)
        owner = _user_sid(self.kernel, self.advapi)
        self.sddl = f'D:P(A;;FA;;;SY)(A;;FA;;;BA)(A;;FA;;;{owner})' + ''.join(
            f'(A;;0x{CLIENT_ACCESS:x};;;{sid})' for sid in sorted(set(user_sids)))
        self.address = address
        self.lock = threading.Lock()
        self.closed = False
        self.pending = self._create(first=True)

    def _create(self, *, first=False):
        descriptor = ctypes.c_void_p()
        if not self.advapi.ConvertStringSecurityDescriptorToSecurityDescriptorW(
                self.sddl, 1, ctypes.byref(descriptor), None):
            raise ctypes.WinError(ctypes.get_last_error())

        class SecurityAttributes(ctypes.Structure):
            _fields_ = [('length', wintypes.DWORD), ('descriptor', ctypes.c_void_p),
                        ('inherit', wintypes.BOOL)]

        attributes = SecurityAttributes(ctypes.sizeof(SecurityAttributes), descriptor, False)
        try:
            handle = self.kernel.CreateNamedPipeW(self.address,
                3 | 0x40000000 | (0x80000 if first else 0),  # duplex/overlapped/exclusive
                4 | 2 | 8,  # message/message-read/reject remote clients
                255, 65536, 65536, 0, ctypes.byref(attributes))
            if handle == ctypes.c_void_p(-1).value:
                raise ctypes.WinError(ctypes.get_last_error())
            return handle
        finally:
            self.kernel.LocalFree(descriptor)

    def accept(self):
        import _winapi
        with self.lock:
            if self.closed:
                raise OSError('reporting listener is closed')
            handle = self.pending
            self.pending = self._create()
        try:
            try:
                pending = _winapi.ConnectNamedPipe(handle, overlapped=True)
            except OSError as exc:
                if exc.winerror != _winapi.ERROR_NO_DATA:
                    raise
            else:
                try:
                    # Poll only this listener's graceful closure, never restart it.
                    while True:
                        waited = _winapi.WaitForSingleObject(pending.event, 100)
                        if waited == _winapi.WAIT_OBJECT_0:
                            break
                        if waited != _winapi.WAIT_TIMEOUT:
                            raise ctypes.WinError(ctypes.get_last_error())
                        if self.closed:
                            raise OSError('reporting listener is closed')
                    # Match CPython's PipeListener completion contract. Its
                    # already-connected path can signal before completion is
                    # visible to a non-waiting GetOverlappedResult call.
                    _, error = pending.GetOverlappedResult(True)
                    if error:
                        raise ctypes.WinError(error)
                except BaseException:
                    pending.cancel()
                    pending.GetOverlappedResult(True)
                    raise
            return PipeConnection(handle)
        except BaseException:
            _winapi.CloseHandle(handle)
            raise

    def close(self):
        with self.lock:
            if not self.closed:
                self.closed = True
                self.kernel.CloseHandle(self.pending)

    def __exit__(self, *exc):
        self.close()


def connect(address, timeout=2.0):
    """Non-starting data connection, requesting only explicit client rights."""
    import _winapi
    from .control_transport import deadline_after, remaining
    deadline = deadline_after(timeout)
    while True:
        remaining(deadline)
        try:
            handle = _winapi.CreateFile(address, CLIENT_ACCESS, 0, _winapi.NULL,
                _winapi.OPEN_EXISTING, _winapi.FILE_FLAG_OVERLAPPED, _winapi.NULL)
            break
        except OSError as exc:
            if exc.winerror != _winapi.ERROR_PIPE_BUSY:
                raise
            time.sleep(min(.02, remaining(deadline)))
    try:
        _winapi.SetNamedPipeHandleState(handle, _winapi.PIPE_READMODE_MESSAGE, None, None)
        return PipeConnection(handle)
    except BaseException:
        _winapi.CloseHandle(handle)
        raise
