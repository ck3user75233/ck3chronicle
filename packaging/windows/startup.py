"""Installed per-user Windows launch controls; components retain runtime ownership."""
from __future__ import annotations

import argparse
from contextlib import contextmanager
import hashlib
import json
import msvcrt
import os
from pathlib import Path
import subprocess
import sys
import threading
import time
from uuid import uuid4
from xml.etree import ElementTree as ET

BUNDLE = Path(__file__).resolve().parent
PYTHON = BUNDLE / 'runtime/python.exe'
COMPONENTS = ('observer', 'handler', 'watcher')
COMMAND = dict(handler='handler-serve', observer='watch-observe', watcher='watch')
STATUS = dict(handler='handler-status', observer='watch-observe-status', watcher='watch-status')
STOP = dict(handler='runtime-stop', observer='watch-observe-stop', watcher='watch-stop')


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + '.' + uuid4().hex + '.tmp')
    try:
        temporary.write_text(json.dumps(value, indent=2) + '\n', encoding='utf-8')
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


def scheduler(operation, tasks=(), **extra):
    shell = Path(os.environ['SystemRoot']) / 'System32/WindowsPowerShell/v1.0/powershell.exe'
    run = subprocess.run([str(shell), '-NoProfile', '-NonInteractive', '-ExecutionPolicy', 'Bypass',
                          '-File', str(BUNDLE / 'scheduler.ps1')],
                         input=json.dumps(dict(operation=operation, tasks=list(tasks), **extra)),
                         capture_output=True, text=True, encoding='utf-8', errors='replace',
                         creationflags=subprocess.CREATE_NO_WINDOW)
    try:
        result = json.loads(run.stdout.lstrip('\ufeff'))
    except ValueError:
        raise RuntimeError(run.stderr or run.stdout or 'Scheduler returned no result')
    if run.returncode:
        raise RuntimeError(json.dumps(result))
    return result


def select(config_path):
    from ck3chronicle import config
    config.configure(Path(config_path).resolve())
    settings = config.watcher_settings()
    runtime = config.ROOT_CK3CHRONICLE.resolve()
    return config, settings, runtime


@contextmanager
def state_lock(folder):
    folder.mkdir(parents=True, exist_ok=True)
    with (folder / 'control.lock').open('a+b') as stream:
        if stream.tell() == 0:
            stream.write(b'0'); stream.flush()
        stream.seek(0)
        deadline = time.monotonic() + 10
        while True:
            try:
                msvcrt.locking(stream.fileno(), msvcrt.LK_NBLCK, 1)
                break
            except OSError:
                if time.monotonic() >= deadline:
                    raise
                time.sleep(.05)
        try:
            yield
        finally:
            stream.seek(0)
            msvcrt.locking(stream.fileno(), msvcrt.LK_UNLCK, 1)


def load_state(folder):
    try:
        return json.loads((folder / 'registration.json').read_text(encoding='utf-8'))
    except FileNotFoundError:
        raise ValueError('Startup is not registered for these settings. Complete Windows Setup first.') from None


def task_definition(component, name, uri, sid, config_path, enabled):
    ns = 'http://schemas.microsoft.com/windows/2004/02/mit/task'
    ET.register_namespace('', ns)
    root = ET.Element('{' + ns + '}Task', version='1.2')
    def add(parent, tag, text=None, **attrs):
        node = ET.SubElement(parent, tag, attrs)
        if text is not None:
            node.text = str(text)
        return node
    info = add(root, 'RegistrationInfo')
    add(info, 'Description', f'CK3Chronicle {component}; use Startup.cmd for graceful controls. {config_path}')
    add(info, 'URI', uri)
    trigger = add(add(root, 'Triggers'), 'LogonTrigger')
    add(trigger, 'Enabled', str(enabled).lower())
    add(trigger, 'UserId', sid)
    add(trigger, 'Delay', 'PT10S')
    principal = add(add(root, 'Principals'), 'Principal', id='User')
    add(principal, 'UserId', sid)
    add(principal, 'LogonType', 'InteractiveToken')
    add(principal, 'RunLevel', 'LeastPrivilege')
    settings = add(root, 'Settings')
    for key, value in dict(MultipleInstancesPolicy='IgnoreNew', DisallowStartIfOnBatteries='false',
                           StopIfGoingOnBatteries='false', AllowHardTerminate='false',
                           StartWhenAvailable='false', RunOnlyIfNetworkAvailable='false').items():
        add(settings, key, value)
    idle = add(settings, 'IdleSettings')
    add(idle, 'StopOnIdleEnd', 'false'); add(idle, 'RestartOnIdle', 'false')
    for key, value in dict(AllowStartOnDemand='true', Enabled='true', Hidden='false',
                           RunOnlyIfIdle='false', WakeToRun='false', ExecutionTimeLimit='PT0S', Priority='7').items():
        add(settings, key, value)
    retry = add(settings, 'RestartOnFailure')
    add(retry, 'Interval', 'PT1M'); add(retry, 'Count', '2')
    action = add(add(root, 'Actions', Context='User'), 'Exec')
    add(action, 'Command', str(BUNDLE / 'runtime/pythonw.exe'))
    add(action, 'Arguments', subprocess.list2cmdline(['-I', '-B', '-X', 'utf8', str(BUNDLE / 'startup.py'),
                                                   '--config', str(config_path), 'action', component]))
    add(action, 'WorkingDirectory', str(BUNDLE))
    return dict(name=name, uri=uri, xml=ET.tostring(root, encoding='unicode'))


def plan(config_path, enabled):
    config, _, runtime = select(config_path)
    who = scheduler('identity')
    key = hashlib.sha256((who['sid'] + '|' + os.path.normcase(str(runtime))).encode()).hexdigest()[:20]
    tasks = {c: task_definition(c, f'CK3Chronicle-{key}-{c}', f'urn:ck3chronicle:{key}:{c}',
                                who['sid'], config.default_config_path(), enabled) for c in COMPONENTS}
    return dict(schema=1, bundle=str(BUNDLE), config=str(config.default_config_path()), runtime=str(runtime),
                identity=who, enabled_at_sign_in=enabled, tasks=tasks,
                inhibited={c: False for c in COMPONENTS}, maintenance=False)


def cli(config_path, command, *arguments):
    run = subprocess.run([str(PYTHON), '-I', '-B', '-X', 'utf8', '-m', 'ck3chronicle.cli',
                          '--config', str(config_path), command, *arguments],
                         capture_output=True, text=True, encoding='utf-8', errors='replace',
                         creationflags=subprocess.CREATE_NO_WINDOW)
    try:
        value = json.loads(run.stdout)
    except ValueError:
        raise RuntimeError(run.stderr or run.stdout or f'{command}: no structured result')
    return value, run.returncode


def exited(process):
    from ck3chronicle.pipeline.process_identity import bound_process
    try:
        with bound_process(process['pid'], process['created_unix_ns']) as (kernel, handle):
            return kernel.WaitForSingleObject(handle, 0) == 0
    except ProcessLookupError:
        return True  # Original identity is gone; never control its replacement.
    except OSError as exc:
        if getattr(exc, 'winerror', None) == 87:
            return True
        raise


def quiet(observation):
    if observation['state'] == 'absent':
        return True
    worker = observation.get('worker') or observation.get('handler')
    return bool(worker and observation.get('configuration_matches', True) and exited(worker['process']))


def reconcile_status(config_path, component, observation):
    """Preserve only an unowned empty/all-NUL Watcher control record."""
    if component not in ('watcher', 'observer') or observation['state'] != 'unavailable':
        return observation
    from ck3chronicle import watcher_control, runtime_logging as logs
    from ck3chronicle.watcher import WatcherLease, WatcherAlreadyRunning
    _, _, runtime = select(config_path)
    role = 'exit_observer' if component == 'observer' else 'watcher'
    try:
        with WatcherLease(runtime, component=role):
            current, _ = cli(config_path, STATUS[component], '--format', 'json')
            if current['state'] != 'unavailable':
                return current
            path = watcher_control.state_path(role)
            with path.open('rb') as stream:
                data = stream.read(65537)
            if len(data) > 65536 or any(data):
                return current
            archive = runtime / 'watch' / 'preserved-status'
            archive.mkdir(parents=True, exist_ok=True)
            destination = archive / (uuid4().hex + '-' + path.name)
            path.rename(destination)
            logs.event(logs.get_logger('startup'), 'managed_status_preserved',
                       component=component, path=str(destination))
            return cli(config_path, STATUS[component], '--format', 'json')[0]
    except WatcherAlreadyRunning as exc:
        current, _ = cli(config_path, STATUS[component], '--format', 'json')
        if current['state'] == 'present':
            return current
        raise RuntimeError(f'Cannot obtain {component} lease; status left unchanged.') from exc


def wait_ready(config_path, component, folder=None, owner=None, seconds=45):
    deadline = time.monotonic() + seconds
    while time.monotonic() < deadline:
        if folder and load_state(folder)['inhibited'][owner]:
            return False
        value, _ = cli(config_path, STATUS[component], '--format', 'json')
        if value['state'] == 'present':
            worker = value.get('worker') or value.get('handler')
            if component != 'handler' or worker.get('state') == 'ready':
                return True
        if value['state'] in ('inaccessible', 'unavailable', 'unresponsive'):
            raise RuntimeError(f'{component} readiness uncertain: {value}')
        time.sleep(.5)
    raise TimeoutError(f'{component} not ready after {seconds} seconds; inspect Startup status and journals')


def action(config_path, component):
    from ck3chronicle import runtime_logging as logs
    from ck3chronicle import config as config_module
    from ck3chronicle.pipeline.process_identity import current_process_identity
    # A console-free wrapper uses the logging owner's formatter/rotation, including
    # startup errors before the selected configuration can be interpreted.
    config_path = Path(config_path).resolve()
    folder = config_path.parent / 'startup'
    state = load_state(folder)
    destination = logs.invocation_log_path(Path(state['runtime']) / 'logging', 'startup-' + component, 'current')
    output = logs.configure_runtime_logging(destination=destination)
    logger = logs.get_logger('startup')
    code = 1
    admitted = False
    process = current_process_identity()
    receipt_path = folder / (component + '-action.json')
    receipt = dict(component=component, process=process, state='preparing', exit_code=None)
    try:
        with state_lock(folder):
            state = load_state(folder)
            if state['bundle'] != str(BUNDLE) or state['config'] != str(config_path):
                raise ValueError('Registered installation differs; use maintenance/update')
            if state['inhibited'][component]:
                code = 0
                logs.event(logger, 'managed_action_inhibited', component=component)
                return 0
            admitted = True
            write_json(receipt_path, receipt)
        config, _, _ = select(config_path)
        if config.handler_launch_mode() != 'external':
            raise ValueError('Managed launch requires handler.launch_mode = external')
        if component == 'watcher':
            for dependency in ('handler', 'observer'):
                if not wait_ready(config_path, dependency, folder, component):
                    code = 0
                    return code
        with state_lock(folder):
            state = load_state(folder)
            if state['inhibited'][component]:
                code = 0
                return code
            observation, _ = cli(config_path, STATUS[component], '--format', 'json')
            observation = reconcile_status(config_path, component, observation)
            if observation['state'] in ('unavailable', 'inaccessible', 'unresponsive'):
                raise RuntimeError(f'{component} startup uncertain: {observation}')
            command = [str(PYTHON), '-I', '-B', '-X', 'utf8', '-m', 'ck3chronicle.cli',
                       '--config', str(config_path), COMMAND[component]]
            child = subprocess.Popen(command, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                     stderr=subprocess.STDOUT, creationflags=subprocess.CREATE_NO_WINDOW)
            receipt.update(state='running', child_pid=child.pid)
            write_json(receipt_path, receipt)
        logs.event(logger, 'managed_action_started', component=component, process=process, command=command)
        # Drain continuously in bounded chunks. The sole logging owner rotates.
        def drain():
            while chunk := child.stdout.read(4096):
                logs.event(logger, 'managed_child_output', component=component,
                           text=chunk.decode('utf-8', errors='replace'))
        reader = threading.Thread(target=drain, name='managed-output')
        reader.start()
        code = child.wait()
        reader.join()
        child.stdout.close()
        if code == 2:
            # Scheduler cannot filter exit values. Persist suppression before
            # disabling; even if that call is denied, queued retries cannot launch.
            with state_lock(folder):
                state = load_state(folder); state['inhibited'][component] = True
                write_json(folder / 'registration.json', state)
            scheduler('disable-task', [state['tasks'][component]])
        return code
    except (ValueError, OSError, config_module.ConfigurationError) as exc:
        code = 2
        logs.event(logger, 'managed_action_invalid', level='ERROR', error=str(exc), component=component)
        with state_lock(folder):
            state = load_state(folder); state['inhibited'][component] = True
            write_json(folder / 'registration.json', state)
        return code
    except Exception as exc:
        logs.event(logger, 'managed_action_failed', level='ERROR', error=str(exc), component=component)
        return code
    finally:
        if admitted:
            receipt.update(state='exited', exit_code=code)
            write_json(receipt_path, receipt)
        logs.event(logger, 'managed_action_exited', component=component, exit_code=code)
        logs.close_runtime_logging(output)


def control(options):
    config_path = Path(options.config).resolve()
    folder = config_path.parent / 'startup'
    config, _, _ = select(config_path)
    operation = options.operation
    if operation == 'prepare':
        value = plan(config_path, options.sign_in)
        target = Path(options.output).resolve()
        target.mkdir(parents=True, exist_ok=False)
        write_json(target / 'plan.json', value)
        for component, item in value['tasks'].items():
            (target / (component + '.xml')).write_text(item['xml'], encoding='utf-8')
        return dict(prepared=str(target), registration_performed=False)
    if operation in ('register', 'update'):
        if config.handler_launch_mode() != 'external':
            raise ValueError('Set [handler] launch_mode = "external" through the owning configuration interface before registration; stop all runtimes before changing settings.')
        value = plan(config_path, options.sign_in)
        with state_lock(folder):
            if operation == 'register' and (folder / 'registration.json').exists():
                raise ValueError('Registration state already exists; inspect status or use update after maintenance')
            if operation == 'update':
                old = load_state(folder)
                if not old.get('maintenance_complete') or not all(old['inhibited'].values()):
                    raise ValueError('Complete maintenance before update')
                if old['identity'] != value['identity'] or old['runtime'] != value['runtime']:
                    raise ValueError('Identity/data relocation requires removal using the old installation first')
                value['enabled_at_sign_in'] = old['enabled_at_sign_in']
                value['tasks'] = {c: task_definition(c, old['tasks'][c]['name'], old['tasks'][c]['uri'],
                    value['identity']['sid'], config_path, old['enabled_at_sign_in']) for c in COMPONENTS}
            for c in COMPONENTS:
                observation, _ = cli(config_path, STATUS[c], '--format', 'json')
                observation = reconcile_status(config_path, c, observation)
                if not quiet(observation):
                    raise RuntimeError(f'{c} not quiescent: {observation}')
            value['maintenance'] = True
            value['inhibited'] = {c: True for c in COMPONENTS}
            write_json(folder / 'registration.json', value)
            # Partial registrations remain explicit and inhibited. No blind retry.
            registered = scheduler(operation, value['tasks'].values())
            write_json(folder / 'scheduler-registration.json', registered)
            value['maintenance'] = False
            value['inhibited'] = {c: False for c in COMPONENTS}
            write_json(folder / 'registration.json', value)
        return dict(registered=registered, started=False)
    if operation == 'status' and not (folder / 'registration.json').exists():
        return dict(registered=False, message='Startup is not registered for these settings. Complete Windows Setup first.')
    state = load_state(folder)
    tasks = state['tasks']
    if operation == 'status':
        try:
            scheduled = scheduler('inspect', tasks.values())
        except RuntimeError as exc:
            scheduled = dict(error=str(exc))
        return dict(registration=state, scheduler=scheduled,
                    components={c: cli(config_path, STATUS[c], '--format', 'json')[0] for c in COMPONENTS},
                    actions={c: json.loads((folder / (c + '-action.json')).read_text(encoding='utf-8'))
                             if (folder / (c + '-action.json')).exists() else None for c in COMPONENTS})
    if state['bundle'] != str(BUNDLE) or state['config'] != str(config_path):
        raise ValueError('Use the registered installation for controls; maintenance/update is required')
    if operation in ('enable', 'disable'):
        with state_lock(folder):
            result = scheduler('trigger', tasks.values(), enabled=operation == 'enable')
            state = load_state(folder); state['enabled_at_sign_in'] = operation == 'enable'
            write_json(folder / 'registration.json', state)
        return result
    if operation == 'start':
        with state_lock(folder):
            state = load_state(folder)
            state['inhibited'] = {c: False for c in COMPONENTS}; state['maintenance'] = False
            write_json(folder / 'registration.json', state)
            scheduler('enable-task', tasks.values())
        for c in COMPONENTS:
            observation, _ = cli(config_path, STATUS[c], '--format', 'json')
            observation = reconcile_status(config_path, c, observation)
            if observation['state'] in ('unavailable', 'inaccessible', 'unresponsive'):
                raise RuntimeError(f'{c} startup uncertain: {observation}')
            scheduler('run', [tasks[c]])
            wait_ready(config_path, c)
        return dict(started=True, components={c: cli(config_path, STATUS[c], '--format', 'json')[0] for c in COMPONENTS})
    if operation in ('stop', 'maintenance', 'remove'):
        components = ('watcher',) if operation == 'stop' else ('watcher', 'handler', 'observer')
        with state_lock(folder):
            state = load_state(folder)
            for c in components:
                state['inhibited'][c] = True
            state['maintenance'] = operation != 'stop'
            state['maintenance_complete'] = False
            write_json(folder / 'registration.json', state)
            scheduler('disable-task', [tasks[c] for c in components])
        results = {}
        for c in components:
            # Observe repeatedly until the wrapper has finished any startup race.
            deadline = time.monotonic() + 45
            while True:
                observation, _ = cli(config_path, STATUS[c], '--format', 'json')
                if observation['state'] == 'present':
                    args = ['--timeout', '30', '--format', 'json']
                    if c != 'handler':
                        args += ['--expected-instance', observation['worker']['instance']]
                    result, code = cli(config_path, STOP[c], *args)
                    results[c] = result
                    if code or not result.get('exit_confirmed', c == 'handler'):
                        raise RuntimeError(f'Incomplete graceful {c} stop: {result}')
                elif not quiet(observation):
                    raise RuntimeError(f'Cannot establish {c} quiescence: {observation}')
                scheduled = scheduler('inspect', [tasks[c]])['tasks'][0]
                receipt = folder / (c + '-action.json')
                action_done = not receipt.exists() or exited(json.loads(receipt.read_text(encoding='utf-8'))['process'])
                if scheduled.get('instances') == 0 and scheduled['state'] != 4 and action_done:
                    break
                if time.monotonic() >= deadline:
                    raise TimeoutError(f'{c} wrapper has not exited; do not replace files')
                time.sleep(.5)
            if c == 'handler':
                # Observer polls at one second; keep it alive through both exits.
                time.sleep(3)
        if operation == 'remove':
            results['removal'] = scheduler('remove', tasks.values())
            archived = folder / ('removed-' + uuid4().hex + '.json')
            (folder / 'registration.json').replace(archived)
        elif operation == 'maintenance':
            with state_lock(folder):
                state = load_state(folder); state['maintenance_complete'] = True
                write_json(folder / 'registration.json', state)
        return dict(stopped=results, inhibited=list(components), maintenance=operation != 'stop')
    raise ValueError('Unknown operation')


def main(arguments=None):
    parser = argparse.ArgumentParser(description='Per-user managed startup. Stop stays stopped until explicit start; enable/disable change future sign-ins only.')
    parser.add_argument('--config', default=str(BUNDLE / 'settings/paths.toml'))
    sub = parser.add_subparsers(dest='operation', required=True)
    for name in ('register', 'update', 'prepare'):
        item = sub.add_parser(name)
        item.add_argument('--sign-in', action='store_true', help='Enable future sign-in trigger (does not start now)')
        if name == 'prepare':
            item.add_argument('--output', required=True)
    for name in ('status', 'start', 'stop', 'enable', 'disable', 'maintenance', 'remove'):
        sub.add_parser(name)
    item = sub.add_parser('action', help=argparse.SUPPRESS)
    item.add_argument('component', choices=COMPONENTS)
    options = parser.parse_args(arguments)
    if options.operation == 'action':
        return action(options.config, options.component)
    try:
        print(json.dumps(control(options), indent=2))
        return 0
    except Exception as exc:
        print(json.dumps(dict(error=str(exc), operation=options.operation,
                              action='Inspect retained settings/startup state and Scheduler; no elevation or force stop attempted.')))
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
