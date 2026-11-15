"""Restart the already activated local r4e route, then ingest the current log."""
from dataclasses import asdict
from datetime import datetime, timezone
import json
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / '.codex-tmp/pipeline-snapshots-20261028'
INSTALL = ROOT / '.ck3chronicle/installations/watcher-runtime-r4e-snapshots-20261028'
OUT = BASE / ('restart-' + datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ'))
CHILDREN = {}

from ck3chronicle import config, watcher_control, exit_observer
from ck3chronicle.watcher import find_process, WatcherLease, WatcherAlreadyRunning
from ck3chronicle.pipeline.process_identity import current_process_identity, bound_process
from ck3chronicle.pipeline.runtime_identity import runtime_identity
from ck3chronicle.pipeline.request_handler import HandlerClient
from ck3chronicle.pipeline.ingestion import ingest_result

def require(condition, message):
    if not condition:
        raise RuntimeError(message)

def save(name, value):
    OUT.mkdir(exist_ok=True)
    (OUT / name).write_text(json.dumps(value, indent=2, default=str), encoding='utf-8')

def check_job(identity):
    require(identity.get('in_job') is False or (
        identity.get('in_job') is True and identity.get('immediate_job_limit_flags') == 0x1800),
        'Use ordinary Windows PowerShell, outside the managed development terminal.')

def observe(role):
    if role == 'handler':
        return client.inspect(timeout=2)
    return {'observer': exit_observer, 'watcher': watcher_control}[role].status()

def validate(role, envelope, *, allow_starting=False):
    worker = envelope['handler' if role == 'handler' else 'worker']
    require(worker['runtime_identity'] == identity, role + ' has a different runtime/config identity.')
    ready = 'ready' if role == 'handler' else 'running'
    allowed = (ready, 'starting') if allow_starting else (ready,)
    require(worker['state'] in allowed, role + ' is not ready: ' + str(worker['state']))
    require(not worker.get('stop_requested'), role + ' is stopping.')
    require(not worker.get('diagnostics', {}).get('thread_failure'), role + ' reports thread failure.')
    check_job(worker['process'])
    return worker

def wait_ready(role, envelope, *, child=None):
    deadline = time.monotonic() + 45
    expected_instance = None
    while time.monotonic() < deadline:
        if child is not None:
            require(child.poll() is None, role + ' exited during startup; inspect its saved output.')
        if envelope['state'] == 'present':
            worker = validate(role, envelope, allow_starting=True)
            if child is not None:
                require(worker['process']['pid'] == child.pid, role + ' differs from the launched child.')
            if expected_instance is None:
                expected_instance = worker['instance']
            require(worker['instance'] == expected_instance, role + ' instance changed while awaiting readiness.')
            save(role + '-last-startup-observation.json', envelope)
            if worker['state'] == ('ready' if role == 'handler' else 'running'):
                save(role + '-ready.json', envelope)
                return worker
        elif expected_instance is not None:
            raise RuntimeError(role + ' became ' + envelope['state'] + ' while awaiting readiness.')
        elif envelope['state'] not in ('absent', 'stale'):
            raise RuntimeError(role + ' observation is uncertain: ' + envelope['state'])
        time.sleep(.5)
        envelope = observe(role)
    raise TimeoutError(role + ' readiness not confirmed after 45 seconds. Existing children were not force-stopped.')

def reconcile_status(role, envelope):
    """Only an unowned, empty or all-NUL control record is safe to set aside."""
    if role not in ('watcher', 'observer') or envelope['state'] != 'unavailable':
        return envelope
    component = 'exit_observer' if role == 'observer' else 'watcher'
    try:
        with WatcherLease(config.ROOT_CK3CHRONICLE, component=component):
            # The worker takes this same lease before publishing its first record
            # and holds it until after its final publication.
            current = observe(role)
            if current['state'] != 'unavailable':
                return current
            path = watcher_control.state_path(component)
            with path.open('rb') as stream:
                data = stream.read(65537)
            if len(data) > 65536 or any(data):
                return current
            # Windows rename does not overwrite an existing destination. A failed
            # archive stops startup; never discard the original as a fallback.
            archived = OUT / ('preserved-' + path.name)
            path.rename(archived)
            print(f'Preserved unusable {role} status: {archived}', flush=True)
            return observe(role)
    except WatcherAlreadyRunning as exc:
        current = observe(role)
        if current['state'] == 'present':
            return current
        raise RuntimeError(f'Cannot obtain {role} lock; status left unchanged.') from exc

def ensure_running(role, command):
    envelope = observe(role)
    save(role + '-before.json', envelope)
    envelope = reconcile_status(role, envelope)
    if envelope['state'] == 'present':
        return wait_ready(role, envelope)
    if role == 'handler':
        require(envelope['state'] == 'absent', 'Handler observation is uncertain; no replacement started.')
    else:
        require(envelope['state'] in ('absent', 'stale'), role + ' observation is uncertain.')
        # A stale configuration alone does not prove a worker exited.
        if envelope.get('worker'):
            old = envelope['worker']['process']
            try:
                with bound_process(old['pid'], old['created_unix_ns']) as (kernel, handle):
                    require(kernel.WaitForSingleObject(handle, 0) == 0, role + ' still has a live worker.')
            except ProcessLookupError:
                pass
            except OSError as exc:
                if getattr(exc, 'winerror', None) != 87:
                    raise
    print('Starting ' + role + '...', flush=True)
    with (OUT / (role + '.stdout.log')).open('ab') as stdout, (OUT / (role + '.stderr.log')).open('ab') as stderr:
        child = subprocess.Popen([sys.executable, '-I', '-B', '-X', 'utf8', '-m', 'ck3chronicle.cli',
                                  '--config', str(INSTALL / 'settings/paths.toml'), command],
                                 cwd=ROOT, stdin=subprocess.DEVNULL, stdout=stdout, stderr=stderr,
                                 creationflags=subprocess.CREATE_NO_WINDOW, close_fds=True)
    CHILDREN[role] = child
    save('launched.json', {key: value.pid for key, value in CHILDREN.items()})
    return wait_ready(role, observe(role), child=child)

def main():
    global identity, client
    require(sys.argv[1:] in ([], ['--watch-only']), 'Use no argument or --watch-only.')
    watch_only = sys.argv[1:] == ['--watch-only']
    require(Path(sys.executable).resolve() == INSTALL / 'runtime/python.exe', 'Wrong interpreter.')
    require('S-1-5-21-161855454-2107645135-2447276469-1002' in
            subprocess.check_output(['whoami', '/user'], text=True), 'Run this in ordinary Owner PowerShell.')
    launch_context = current_process_identity()
    check_job(launch_context)
    config.configure(INSTALL / 'settings/paths.toml')
    identity = runtime_identity()
    expected = json.loads((BASE / 'live-acceptance.json').read_text())['runtime_identity']
    require(identity == expected, 'Activated runtime/config changed; inspect before restart.')
    require(config.handler_launch_mode() == 'external', 'External handler mode required.')
    if not watch_only:
        require(find_process('ck3.exe') is None, 'Close CK3 before restarting and ingesting its current log.')
    save('launch-context.json', launch_context)
    client = HandlerClient(config.watcher_settings().database)
    handler = ensure_running('handler', 'handler-serve')
    observer = ensure_running('observer', 'watch-observe')
    watcher = ensure_running('watcher', 'watch')
    deadline = time.monotonic() + 45
    while time.monotonic() < deadline:
        current = observe('watcher')
        observed = observe('observer')
        if (current['state'] == observed['state'] == 'present'
                and current['worker']['instance'] == watcher['instance']
                and current['worker']['progress'].get('polls', 0) > watcher['progress'].get('polls', 0)
                and (((observed['worker'].get('targets', {}).get('watcher') or {}).get('worker')) or {}).get('instance') == watcher['instance']
                and (((observed['worker'].get('targets', {}).get('handler') or {}).get('handler')) or {}).get('instance') == handler['instance']):
            break
        require(all(child.poll() is None for child in CHILDREN.values()), 'A launched worker exited.')
        time.sleep(.5)
    else:
        raise TimeoutError('Watcher progress / observer attachment not confirmed.')
    save('running.json', dict(handler=observe('handler'), watcher=current, observer=observed))
    if watch_only:
        save('completed.json', dict(runtime_identity=identity, mode='watch-only',
                                   watcher_instance=watcher['instance'],
                                   completed_utc=datetime.now(timezone.utc).isoformat()))
        print(json.dumps(dict(watcher='running', mode='watch-only', evidence=str(OUT)), indent=2), flush=True)
        raise SystemExit(0)
    print('Watcher is running. Submitting the current CK3 error.log; ingestion handles duplicates...', flush=True)
    require(find_process('ck3.exe') is None, 'CK3 started; Watcher is running, but manual ingestion is deferred.')
    ref = client.submit('ingest', dict(error_log=str(config.ROOT_LOGS / 'error.log'),
                                      captures_root=str(config.ROOT_CK3CHRONICLE / 'pending')))
    save('ingest-request.json', asdict(ref))
    result = ingest_result(client.result(ref))
    save('ingest-result.json', asdict(result))
    require(result.error is None and result.run_id is not None, 'Ingestion not confirmed: ' + str(result))
    save('completed.json', dict(runtime_identity=identity, run_id=result.run_id, status=result.status,
                                warnings=result.warnings, completed_utc=datetime.now(timezone.utc).isoformat()))
    print(json.dumps(dict(watcher='running', ingestion_status=result.status, run_id=result.run_id,
                          warnings=result.warnings, evidence=str(OUT)), indent=2), flush=True)

if __name__ == '__main__':
    try:
        main()
    except Exception as exc:
        save('failure.json', dict(error=str(exc), exception_class=type(exc).__name__,
                                 children={key: dict(pid=value.pid, exit_code=value.poll()) for key, value in CHILDREN.items()}))
        print('Not completed: ' + str(exc) + '\nEvidence: ' + str(OUT), file=sys.stderr, flush=True)
        raise SystemExit(1)

