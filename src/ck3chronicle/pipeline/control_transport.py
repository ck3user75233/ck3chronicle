"""Bounded non-starting control exchange on the handler's existing JSON pipe."""
import json
import math
import time


def deadline_after(timeout):
    if not isinstance(timeout, (int, float)) or not math.isfinite(timeout) or timeout <= 0:
        raise ValueError('timeout must be a finite positive number')
    return time.monotonic() + timeout


def remaining(deadline):
    value = deadline - time.monotonic()
    if value <= 0:
        raise TimeoutError('runtime control deadline expired; no force termination performed')
    return value


def exchange(address, message, deadline, *, access_mask=None):
    # Same message-mode named pipe and JSON encoding as ordinary HandlerClient.
    # Overlapped control I/O has a deadline, unlike the ordinary blocking RPC.
    import _winapi
    if access_mask is None:
        access_mask = _winapi.GENERIC_READ | _winapi.GENERIC_WRITE

    def call(stage, function, *args, **kwargs):
        try:
            return function(*args, **kwargs)
        except OSError as exc:
            # Preserve the actual Windows exception/code for public diagnostics.
            exc.runtime_control_stage = stage
            raise

    def finish(overlapped):
        try:
            result = _winapi.WaitForSingleObject(overlapped.event,
                max(1, min(0xFFFFFFFE, math.ceil(remaining(deadline) * 1000))))
            if result == _winapi.WAIT_TIMEOUT:
                raise TimeoutError('handler control did not acknowledge before deadline')
            if result != _winapi.WAIT_OBJECT_0:
                raise OSError(f'control wait failed: {result}')
            count, error = overlapped.GetOverlappedResult(False)
            if error:
                raise OSError(error, f'handler control I/O failed: {error}')
            return count
        except BaseException:
            overlapped.cancel()
            overlapped.GetOverlappedResult(True)
            raise

    while True:
        remaining(deadline)
        try:
            handle = call('open_pipe', _winapi.CreateFile,
                address, access_mask,
                0, _winapi.NULL, _winapi.OPEN_EXISTING, _winapi.FILE_FLAG_OVERLAPPED, _winapi.NULL)
            break
        except OSError as exc:
            if exc.winerror != _winapi.ERROR_PIPE_BUSY:
                raise
            time.sleep(min(.02, remaining(deadline)))
    try:
        call('set_message_mode', _winapi.SetNamedPipeHandleState,
             handle, _winapi.PIPE_READMODE_MESSAGE, None, None)
        payload = json.dumps(message).encode('utf-8')
        overlapped, _ = call('write_request', _winapi.WriteFile, handle, payload, overlapped=True)
        call('write_request', finish, overlapped)
        # Control envelopes contain identities, not database rows or raw evidence.
        overlapped, _ = call('read_reply', _winapi.ReadFile, handle, 65536, overlapped=True)
        call('read_reply', finish, overlapped)
        return json.loads(overlapped.getbuffer())
    finally:
        _winapi.CloseHandle(handle)
