"""Dedicated handler executable: python -m ck3chronicle.pipeline.database_handler DB.

One preparation thread and one serial database worker. Only the latter opens
SQLite. The pipe listener is exclusive for the canonical database path.
"""
from collections import OrderedDict
from contextlib import ExitStack
from concurrent.futures import Future, ThreadPoolExecutor
from datetime import datetime, timezone
from multiprocessing.connection import Listener
from queue import Queue, Empty
import os
from pathlib import Path
import sqlite3
import sys
import threading
import time
import uuid

from ..runtime_logging import (configure_runtime_logging, close_runtime_logging,
                               context_fields, event, get_logger, log_context,
                               process_diagnostics)

from .domain import RunAccounting, ReviewMetadata, RunResult
from .repository import DuplicateRunError, RunWriteError, open_database
from .request_handler import (COMPLETED, ENQUEUED, NOT_COMPLETED, OPERATIONS, READ_OPERATIONS,
                              RequestRef, RequestResult, _address, _receive, _send)

logger = get_logger('handler')
worker_logger = get_logger('database_worker')
preparation_logger = get_logger('preparation')


def _contention(exc):
    while exc is not None:
        if isinstance(exc, sqlite3.Error):
            if getattr(exc, 'sqlite_errorcode', 0) & 255 in (sqlite3.SQLITE_BUSY, sqlite3.SQLITE_LOCKED):
                return True
        exc = exc.__cause__
    return False


def _failed(exc):
    details = {key: str(value) for key in ('capture_directory', 'published_run_id', 'staging_reference')
               if (value := getattr(exc, key, None)) is not None}
    if getattr(exc, 'warnings', ()):
        details['warnings'] = list(exc.warnings)
    return RequestResult(NOT_COMPLETED, error=str(exc), exception_class=type(exc).__name__, details=details)


class _Request:
    def __init__(self, instance, operation):
        self.ref = RequestRef(instance, uuid.uuid4().hex, datetime.now(timezone.utc).isoformat())
        self.operation = operation
        self.started = time.monotonic()
        self.outcome = RequestResult(ENQUEUED)
        self.done = threading.Event()


class _Handler:
    """Infrastructure implementation; never constructed by runtime callers."""
    def __init__(self, database, diagnostics):
        self.database = database
        self.diagnostics = diagnostics
        self.instance = uuid.uuid4().hex
        self.log_fields = dict(database=str(database), handler_instance=self.instance)
        event(logger, 'handler_started', **self.log_fields)
        self.requests = {}
        self.terminals = OrderedDict()
        self.lock = threading.Lock()
        self.stopping = threading.Event()
        self.ready = threading.Event()
        self.open_error = None
        self.queue = Queue()
        self.preparation = ThreadPoolExecutor(max_workers=1, thread_name_prefix='ingest-preparation')
        self.worker = threading.Thread(target=self._database_worker, name='database-worker')
        self.worker.start()

    def _finish(self, request, outcome):
        with self.lock:
            if request.done.is_set():
                return
            request.outcome = outcome
            value = outcome.value
            run_id = value.get('run_id') if isinstance(value, dict) else getattr(value, 'run_id', None)
            fields = dict(self._request_fields(request), status=outcome.status,
                          elapsed_seconds=time.monotonic() - request.started)
            if run_id is not None:
                fields['run_id'] = run_id
            directory = getattr(value, 'capture_directory', None) or (outcome.details or {}).get('capture_directory')
            if directory is not None:
                fields['capture_directory'] = str(directory)
            if outcome.error:
                fields.update(error=outcome.error, exception_class=outcome.exception_class)
            if getattr(value, 'warnings', ()):
                fields['warnings'] = value.warnings
            event(logger, 'request_completed' if outcome.status == COMPLETED else 'request_not_completed',
                  level='ERROR' if outcome.error else 'INFO', **fields)
            self.terminals[request.ref.request_id] = None
            # Whole public operations only; unfinished requests never enter this cache.
            if len(self.terminals) > 1024:
                oldest, _ = self.terminals.popitem(last=False)
                del self.requests[oldest]
            # Existing waiters hold the request object independently of lookup.
            request.done.set()

    def _request_fields(self, request):
        return dict(self.log_fields, request_id=request.ref.request_id,
                    enqueued_at=request.ref.enqueued_at, operation=request.operation)

    def _retry(self, callback, *, wait_state=None, **fields):
        owns_wait = wait_state is None
        waiting = [None] if owns_wait else wait_state
        while True:
            try:
                value = callback()
                if owns_wait and waiting[0] is not None:
                    event(worker_logger, 'database_wait_resumed',
                          elapsed_seconds=time.monotonic() - waiting[0], **fields)
                return value
            except Exception as exc:
                if not _contention(exc):
                    raise
                if waiting[0] is None:
                    waiting[0] = time.monotonic()
                    event(worker_logger, 'database_wait_started', **fields)
                if self.stopping.wait(.05):
                    raise

    def _open_database(self, fields, *, wait_state=None, reopening=False):
        storage = self._retry(lambda: open_database(self.database), wait_state=wait_state, **fields)
        storage.connection.execute('PRAGMA busy_timeout=100')
        event(worker_logger, 'database_opened', level='DEBUG' if reopening else 'INFO', **fields)
        return storage

    def _close_database(self, storage, fields, *, reopening=False):
        storage.close()
        event(worker_logger, 'database_closed', level='DEBUG' if reopening else 'INFO', **fields)

    def _database_worker(self):
        try:
            self._run_database_worker()
        except BaseException:
            # Reject new work and unblock waiters without asserting a rollback.
            failure = RuntimeError('database worker terminated; operation outcome unavailable')
            with self.lock:
                self.open_error = failure
                queued = []
                while True:
                    try:
                        item = self.queue.get_nowait()
                    except Empty:
                        break
                    if item is not None:
                        queued.append(item[2])
            for future in queued:
                if not future.done():
                    future.set_exception(failure)
            self.ready.set()
            raise  # process diagnostics preserves the uncaught thread traceback

    def _run_database_worker(self):
        storage = None
        try:
            try:
                storage = self._open_database(dict(self.log_fields, operation='open_database'))
                # Short SQLite waits, followed by internal retries of the complete
                # operation. Preparation is retained while the final write waits.
                event(logger, 'handler_ready', **self.log_fields)
            except Exception as exc:
                event(worker_logger, 'database_open_failed', level='ERROR', exc_info=True, **self.log_fields)
                self.open_error = exc
                return
            finally:
                self.ready.set()
            while True:
                item = self.queue.get()
                if item is None:
                    break
                operation, arguments, future, context, queued = item
                fields = dict(context, **self.log_fields, operation=operation)
                started = time.monotonic()
                waiting = [None]
                event(worker_logger, 'database_operation_started',
                      queue_wait_seconds=started - queued, **fields)
                value = None
                try:
                    if self.stopping.is_set():
                        raise RuntimeError('handler shut down before operation completed')
                    if storage is None:
                        storage = self._open_database(fields)
                    while True:
                        try:
                            value = (storage.metadata if operation == 'metadata'
                                     else getattr(storage, operation)(**arguments))
                            break
                        except RunWriteError as exc:
                            # A commit error is not permission to replay. Reopen
                            # and consult accepted hashes before cleanup or retry.
                            if _contention(exc) and waiting[0] is None:
                                waiting[0] = time.monotonic()
                                event(worker_logger, 'database_wait_started', **fields)
                            elif not _contention(exc):
                                event(worker_logger, 'database_write_uncertain', level='WARNING',
                                      exc_info=True, **fields)
                            self._close_database(storage, fields, reopening=True)
                            storage = None
                            storage = self._open_database(fields, wait_state=waiting, reopening=True)
                            existing = self._retry(lambda: storage.find_run_by_log_hash(arguments['log_sha256']), wait_state=waiting, **fields)
                            if existing:
                                if existing['run_id'] != exc.published_run_id:
                                    raise DuplicateRunError(existing['run_id']) from exc
                                metadata = self._retry(lambda: storage.read_review_metadata(existing['run_id']), wait_state=waiting, **fields)
                                metadata.pop('run_id')
                                value = RunResult(existing['run_id'], storage.metadata['database_id'],
                                    existing['log_sha256'], RunAccounting(existing['counters']), ReviewMetadata(**metadata))
                                break
                            if exc.published_run_id:
                                self._retry(lambda: storage.cleanup_unaccepted(exc.published_run_id), wait_state=waiting, **fields)
                            if not _contention(exc) or self.stopping.wait(.05):
                                raise
                        except Exception as exc:
                            if not _contention(exc):
                                raise
                            if waiting[0] is None:
                                waiting[0] = time.monotonic()
                                event(worker_logger, 'database_wait_started', **fields)
                            if self.stopping.wait(.05):
                                raise
                    if waiting[0] is not None:
                        event(worker_logger, 'database_wait_resumed',
                              elapsed_seconds=time.monotonic() - waiting[0], **fields)
                    run_id = value.get('run_id') if isinstance(value, dict) else getattr(value, 'run_id', None)
                    event(worker_logger, 'database_operation_completed',
                          elapsed_seconds=time.monotonic() - started,
                          **dict(fields, **({'run_id': run_id} if run_id is not None else {})))
                    future.set_result(value)
                except Exception as exc:
                    event(worker_logger, 'database_operation_not_completed',
                          level='INFO' if isinstance(exc, DuplicateRunError) else 'ERROR',
                          exc_info=not isinstance(exc, DuplicateRunError), error=str(exc),
                          elapsed_seconds=time.monotonic() - started, **fields)
                    future.set_exception(exc)
                except BaseException:
                    if not future.done():
                        future.set_exception(RuntimeError('database worker terminated; operation outcome unavailable'))
                    raise
                finally:
                    # Never retain prepared raw/classifier objects while idle.
                    del item, arguments, future, value
        finally:
            if storage is not None:
                self._close_database(storage, self.log_fields)

    def database_call(self, operation, arguments):
        future = Future()
        with self.lock:
            if self.open_error is not None:
                raise self.open_error
            if self.stopping.is_set():
                raise RuntimeError('handler shut down before operation completed')
            self.queue.put((operation, arguments, future, context_fields(), time.monotonic()))
        return future.result()

    def _prepare(self, request, arguments):
        from .ingestion import _ingest, _complete_run_playset
        try:
            if self.stopping.is_set():
                raise RuntimeError('handler shut down before preparation')
            with log_context(**self._request_fields(request)):
                event(preparation_logger, 'preparation_started',
                      **{key: str(arguments[key]) for key in ('capture_directory', 'error_log') if arguments.get(key)},
                      queue_wait_seconds=time.monotonic() - request.started)
                if request.operation == 'complete_run_playset':
                    value = _complete_run_playset(self.database_call, self.stopping, **arguments)
                    outcome = RequestResult(COMPLETED, value)
                else:
                    value = _ingest(self.database_call, self.stopping, **arguments)
                    outcome = RequestResult(value.status, value)
            self._finish(request, outcome)
        except Exception as exc:
            event(preparation_logger, 'preparation_not_completed', level='ERROR', exc_info=True,
                  **self._request_fields(request))
            self._finish(request, _failed(exc))
        except BaseException as exc:
            # ThreadPoolExecutor retains BaseException in a private Future;
            # explicitly report it and fail the host, rather than lose traceback.
            self.diagnostics.thread_failure.set()
            self.diagnostics.exception(type(exc), exc, exc.__traceback__, threading.current_thread().name)
            self._finish(request, RequestResult(NOT_COMPLETED,
                error='preparation terminated; operation outcome unavailable'))
            raise

    def submit(self, operation, arguments):
        if operation not in OPERATIONS or not isinstance(arguments, dict):
            raise ValueError('defined operation and arguments object required')
        with self.lock:
            if self.open_error is not None:
                raise self.open_error
            if self.stopping.is_set():
                raise RuntimeError('handler is shutting down')
            request = _Request(self.instance, operation)
            self.requests[request.ref.request_id] = request
            event(logger, 'request_accepted', **self._request_fields(request))
            if operation in {'ingest', 'complete_run_playset'}:
                self.preparation.submit(self._prepare, request, arguments)
            else:
                future = Future()
                def finish(done):
                    try:
                        self._finish(request, RequestResult(COMPLETED, done.result()))
                    except Exception as exc:
                        self._finish(request, _failed(exc))
                future.add_done_callback(finish)
                self.queue.put((operation, arguments, future, self._request_fields(request), time.monotonic()))
            return request.ref

    def wait(self, ref, timeout, *, read_only=False):
        with self.lock:
            request = self.requests.get(ref['request_id']) if ref['instance'] == self.instance else None
        if request is None:
            raise LookupError('request result is no longer retained by this handler')
        if read_only and request.operation not in READ_OPERATIONS:
            raise PermissionError('reporting access cannot retrieve non-read request results')
        request.done.wait(timeout)
        return request.outcome

    def close(self):
        with self.lock:
            if self.stopping.is_set():
                return
            self.stopping.set()
            event(logger, 'handler_shutdown_started', **self.log_fields)
            self.queue.put(None)
        # The active DB operation finishes its publication/transaction boundary.
        # Queued DB work is rejected; preparation releases its capture lock.
        self.worker.join()
        self.preparation.shutdown(wait=True)
        for request in tuple(self.requests.values()):
            if not request.done.is_set():
                self._finish(request, RequestResult(NOT_COMPLETED, error='handler shut down'))
        event(logger, 'handler_stopped', **self.log_fields)


def serve(database):
    # AF_PIPE uses FILE_FLAG_FIRST_PIPE_INSTANCE. Bind BEFORE opening SQLite.
    # Even a direct second module launch cannot open a second runtime connection.
    from ..config import reporting_client_sids
    readers = reporting_client_sids()
    with ExitStack() as resources:
        listener = resources.enter_context(Listener(_address(database), family='AF_PIPE'))
        reporting = None
        if readers:
            from .reporting_transport import ReportingListener
            reporting = resources.enter_context(ReportingListener(_address(database) + '-reporting', readers))
        # Bind before configuring a rotating file: a direct second launch must
        # never share the live owner's output, even during bootstrap.
        output = configure_runtime_logging(database=database)
        diagnostics = None
        try:
            with process_diagnostics('handler', database=database) as diagnostics:
                _serve_connected(database, listener, diagnostics, reporting=reporting)
        except Exception as exc:
            from ..config import ConfigurationError
            if isinstance(exc, ConfigurationError):
                raise
            # The diagnostic context already retained the unhandled traceback.
            # Only bootstrap failures before that context need a JSONL traceback.
            event(logger, 'handler_failed', level='ERROR', exc_info=diagnostics is None,
                  error=str(exc), exception_class=type(exc).__name__, database=str(database))
            raise SystemExit(1)
        finally:
            close_runtime_logging(output)


def _serve_connected(database, listener, diagnostics, *, reporting=None):
    from .runtime_identity import runtime_identity
    from .process_identity import current_process_identity
    from .. import config
    identity = runtime_identity()
    process = current_process_identity()
    runtime_root = str(config.ROOT_CK3CHRONICLE)
    handler = _Handler(Path(database).resolve(), diagnostics)
    exit_requested = threading.Event()
    shutdown_lock = threading.Lock()

    def handle(connection, read_only=False):
        shutdown_completed = False
        with connection:
            try:
                message = _receive(connection)
                command = message['command']
                if read_only:
                    if command not in ('inspect', 'hello', 'submit', 'wait'):
                        raise PermissionError('reporting endpoint does not permit control commands')
                    if command == 'submit' and message.get('operation') not in READ_OPERATIONS:
                        raise PermissionError('reporting endpoint permits only stored-record read operations')
                if command in ('hello', 'submit') and message.get('runtime_identity') != identity:
                    raise RuntimeError('handler application/configuration differs; stop observation and run runtime-stop before retrying')
                if command == 'inspect':
                    reply = dict(protocol_version=1, instance=handler.instance, pid=os.getpid(),
                        worker_id=handler.worker.ident, runtime_identity=identity, process=process,
                        runtime_root=runtime_root, diagnostics=diagnostics.status(),
                        access='reporting' if read_only else 'control',
                        state='stopping' if handler.stopping.is_set() else
                              'failed' if handler.open_error is not None else
                              'ready' if handler.ready.is_set() else 'starting')
                    _send(connection, reply)
                    return
                if command == 'shutdown':
                    if message.get('instance') != handler.instance:
                        raise RuntimeError('shutdown target is stale; handler instance differs')
                    with shutdown_lock:
                        handler.close()
                    shutdown_completed = True
                    _send(connection, {})
                    return
                handler.ready.wait()
                if handler.open_error is not None:
                    raise handler.open_error
                if command == 'hello':
                    if handler.stopping.is_set():
                        raise RuntimeError('handler is shutting down')
                    reply = dict(protocol_version=1, instance=handler.instance, pid=os.getpid(),
                                 worker_id=handler.worker.ident, runtime_identity=identity, process=process)
                elif command == 'submit':
                    reply = handler.submit(message['operation'], message['arguments'])
                elif command == 'wait':
                    try:
                        reply = handler.wait(message['ref'], message['timeout'], read_only=read_only)
                    except LookupError as exc:
                        reply = dict(result_unavailable=str(exc))
                else:
                    raise ValueError('unsupported handler command')
                _send(connection, reply)
            except (EOFError, BrokenPipeError):
                pass  # client departure does not cancel accepted work
            except Exception as exc:
                try:
                    _send(connection, dict(admission_error=f'{type(exc).__name__}: {exc}'))
                except (OSError, EOFError):
                    pass
            finally:
                if handler.open_error is not None or shutdown_completed:
                    exit_requested.set()

    def accept(endpoint, read_only=False):
        while not exit_requested.is_set():
            try:
                connection = endpoint.accept()
            except OSError:
                if exit_requested.is_set():
                    return
                raise
            threading.Thread(target=handle, args=(connection, read_only), daemon=True).start()

    threading.Thread(target=accept, args=(listener,), name='database-pipe', daemon=True).start()
    if reporting is not None:
        threading.Thread(target=accept, args=(reporting, True),
                         name='database-reporting-pipe', daemon=True).start()
    try:
        while not exit_requested.wait(.1):
            if diagnostics.thread_failure.is_set():
                raise RuntimeError('handler background thread failed; see fault output')
        if diagnostics.thread_failure.is_set():
            raise RuntimeError('handler background thread failed; see fault output')
        if handler.open_error is not None:
            raise RuntimeError(f'handler database unavailable: {handler.open_error}') from handler.open_error
    finally:
        exit_requested.set()
        if reporting is not None:
            reporting.close()
        with shutdown_lock:
            if not handler.stopping.is_set():
                handler.close()


if __name__ == '__main__':
    # Pre-configuration exceptions reach the launcher's bootstrap stderr file.
    import argparse
    from .. import config
    parser = argparse.ArgumentParser()
    parser.add_argument('database', type=Path)
    parser.add_argument('--config', type=Path)
    arguments = parser.parse_args()
    try:
        config.configure(arguments.config)
        config.load_config()
        serve(arguments.database.resolve())
    except config.ConfigurationError as exc:
        print(f'ERROR [configuration]: {exc}', file=sys.stderr)
        raise SystemExit(2)
