"""Observe worker exits independently; never submit, retry, repair or restart.

Synchronous entry for the separately owned Windows-managed launch route. Merely
calling run() does not establish job/console independence.
"""
import ctypes
from ctypes import wintypes
from datetime import datetime, timezone

from . import config
from .pipeline.process_identity import bound_process
from .pipeline.request_handler import HandlerClient
from .runtime_logging import (configure_runtime_logging, close_runtime_logging,
    event, get_logger, invocation_log_path, logging_settings, process_diagnostics, runtime_log_path)
from .watcher import WatcherLease
from .watcher_control import (ControlHost, component_status, component_stop,
    exit_code, utc_now, verify_image)


def status(timeout=2.0, *, expected_instance=None):
    return component_status('exit_observer', timeout, expected_instance=expected_instance)


def stop(timeout=30.0, *, expected_instance=None):
    return component_stop('exit_observer', timeout, expected_instance=expected_instance)


class _Target:
    def __init__(self, role, identity):
        self.role, self.identity = role, identity
        self.attached_at = utc_now()
        process = identity['process']
        self.context = bound_process(process['pid'], process['created_unix_ns'])
        self.kernel, self.handle = self.context.__enter__()
        try:
            verify_image(self.kernel, self.handle, process)
        except BaseException:
            self.close()
            raise

    def close(self):
        if self.context is not None:
            self.context.__exit__(None, None, None)
            self.context = None

    def exited(self):
        result = self.kernel.WaitForSingleObject(self.handle, 0)
        if result not in (0, 0x102):
            raise OSError(f'target wait failed: {result}')
        return result == 0

    def exit_evidence(self):
        code = exit_code(self.kernel, self.handle)
        times = [wintypes.FILETIME() for _ in range(4)]
        exit_at, exit_ns, limitation = None, None, None
        if self.kernel.GetProcessTimes(self.handle, *(ctypes.byref(value) for value in times)):
            ticks = times[1].dwHighDateTime << 32 | times[1].dwLowDateTime
            if ticks:
                exit_ns = (ticks - 116444736000000000) * 100
                exit_at = datetime.fromtimestamp(exit_ns / 1e9, timezone.utc).isoformat()
        else:
            limitation = str(ctypes.WinError(ctypes.get_last_error()))
        return dict(target=self.role, identity=self.identity, attached_at=self.attached_at,
            detected_at=utc_now(), exit_time_utc=exit_at, exit_unix_ns=exit_ns,
            exit_code_decimal=code, exit_code_hex=f'0x{code:08X}',
            last_observed_heartbeat=self.identity.get('heartbeat'),
            last_observed_progress=self.identity.get('progress'),
            exit_time_limitation=limitation, terminating_actor='unknown')


def run():
    root = config.ROOT_CK3CHRONICLE.resolve()
    client = HandlerClient(config.watcher_settings().database)
    logger = get_logger('exit_observer')
    targets, completed, previous_observations = {}, set(), {}
    # This is a snapshot of the prior observer, not reconstructed availability.
    previous = status()
    with WatcherLease(root, component='exit_observer'):
        destination = invocation_log_path(runtime_log_path(runtime_root=root).parent,
                                          'exit_observer', 'events')
        handler = configure_runtime_logging(destination=destination, settings=logging_settings())
        try:
            with process_diagnostics('exit_observer', runtime_root=root) as diagnostics:
                with ControlHost('exit_observer', diagnostics) as control:
                    event(logger, 'observer_started', identity=control.record,
                          previous_observer=previous, coverage_before_attachment='unobserved',
                          launch_independence='requires installed-route evidence')
                    iterations = 0

                    def discover(role, observation, field):
                        identity = observation.get(field)
                        fingerprint = (observation['state'],
                            identity.get('instance') if identity else None, observation.get('error'))
                        if previous_observations.get(role) != fingerprint:
                            event(logger, 'target_availability', target=role, observation=observation)
                            previous_observations[role] = fingerprint
                        if not identity:
                            return
                        key = (role, identity['instance'])
                        if key in targets:
                            targets[key].identity = identity
                            return
                        if observation['state'] != 'present' or key in completed:
                            return
                        try:
                            target = _Target(role, identity)
                        except (OSError, ValueError, KeyError, TypeError) as exc:
                            # Retry attachment only after availability/identity changes;
                            # this event explicitly bounds the unattached interval.
                            if fingerprint != attachment_failures.get(role):
                                event(logger, 'target_attachment_unavailable', target=role,
                                      identity=identity, error=str(exc))
                                attachment_failures[role] = fingerprint
                            return
                        targets[key] = target
                        event(logger, 'target_attached', target=role, identity=identity,
                              attached_at=target.attached_at, attached_after_process_start=True,
                              already_exited=target.exited())

                    def collect_exits():
                        for key, target in tuple(targets.items()):
                            if target.exited():
                                event(logger, 'target_exited', **target.exit_evidence())
                                target.close()
                                del targets[key]
                                completed.add(key)
                        # Only suppress repeat attachment to the latest visible instances.
                        visible = {(role, value[1]) for role, value in previous_observations.items()}
                        completed.intersection_update(visible)

                    attachment_failures = {}
                    try:
                        while not control.requested():
                            if diagnostics.thread_failure.is_set():
                                raise RuntimeError('observer background thread failed; see fault output')
                            collect_exits()
                            watcher = component_status('watcher')
                            handler_status = client.inspect(timeout=1.0)
                            discover('watcher', watcher, 'worker')
                            discover('handler', handler_status, 'handler')
                            collect_exits()
                            iterations += 1
                            control.publish(state='running', progress=dict(iterations=iterations,
                                observed_at=utc_now(), targets=len(targets)),
                                targets=dict(watcher=watcher, handler=handler_status))
                            control.wait(1.0)
                    except KeyboardInterrupt:
                        control.publish(stop_requested=True, state='stopping', stop_reason='interrupt')
                    finally:
                        # In maintenance the caller stops targets first, then observer.
                        # A still-alive target is explicitly coverage-ended, not exited.
                        collect_exits()
                        for target in targets.values():
                            event(logger, 'target_detached', target=target.role,
                                  identity=target.identity, reason='observer_stopping',
                                  exit_observed=False)
                            target.close()
                        targets.clear()
                    control.publish(state='stopped', stop_reason='intentional')
                    event(logger, 'observer_stopped', instance=control.record['instance'],
                          reason='intentional', iterations=iterations)
        finally:
            for target in targets.values():
                target.close()
            close_runtime_logging(handler)
    return 0
