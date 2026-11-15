"""Reusable recent-run file report, named-mod supplement and native review appendix."""
from datetime import datetime, timezone
import json
from pathlib import Path
import sys
import zipfile
import shutil

from .. import config
from ..pipeline.request_handler import HandlerClient, COMPLETED
from .stages import run_stage

HERE = Path(__file__).resolve().parent
LIMITS = {'top_diagnostics': 5, 'top_mods': 3, 'top_files': 20, 'top_syntax': 5}


def options(args, supplied, prior=None):
    result = dict(prior or {})
    for key, default in LIMITS.items():
        value = getattr(args, key, None)
        value = supplied.get(key, result.get(key, default)) if value is None else value
        if type(value) is not int or value < 0:
            raise ValueError(key + ' must be a nonnegative integer')
        result[key] = value
    configured_files = supplied.get('files', result.get('files', []))
    if not isinstance(configured_files, list):
        raise ValueError('files must be a list')
    files = [*configured_files, *args.file]
    if not isinstance(files, list) or any(not isinstance(p, str) or not p or ':' in p or p.startswith(('/', '\\')) or '..' in p.replace('\\', '/').split('/') for p in files):
        raise ValueError('files must contain exact game-relative paths')
    result['files'] = sorted(set(p.replace('\\', '/') for p in files))
    result['selection_note'] = supplied.get('selection_note', result.get('selection_note', ''))
    if not isinstance(result['selection_note'], str):
        raise ValueError('selection_note must be text')
    result['exclude_latest_zero'] = supplied.get('exclude_latest_zero', result.get('exclude_latest_zero', True))
    if type(result['exclude_latest_zero']) is not bool:
        raise ValueError('exclude_latest_zero must be boolean')
    return result


def choose_runs(runs, selected, latest, excluded, exclude_crashes):
    runs = sorted(runs, key=lambda r: (r['processed_at'], r['run_id']))
    known = {r['run_id'] for r in runs}
    missing = (set(selected or []) | set(excluded)) - known
    if missing:
        raise ValueError('Unknown Runs: ' + ', '.join(sorted(missing)))
    omitted = []
    kept = []
    for run in runs:
        facts = run.get('facts', {})
        crash = facts.get('termination_kind') == 'crash' or bool(facts.get('crash'))
        reason = 'Explicit owner exclusion' if run['run_id'] in excluded else 'Recorded crash' if exclude_crashes and crash else None
        if reason:
            omitted.append({'run_id': run['run_id'], 'reason': reason, 'facts': facts})
        elif selected is None or run['run_id'] in selected:
            kept.append(run)
    return (kept if selected else kept[-latest:]), omitted


def retained_inputs(directories):
    """Import existing public-handler snapshots without opening a database."""
    found = {}
    for directory in directories:
        directory = directory.resolve()
        inventory = load(directory / 'source-inventory/report-sources.json')
        for path in sorted(directory.glob('R*/snapshot.json')):
            snapshot = load(path)
            label = path.parent.name
            rid = snapshot['run']['run_id']
            if rid in found and found[rid][0] != snapshot:
                raise ValueError('Conflicting retained snapshot: ' + rid)
            # Later supplied reports carry forward earlier evidence and add new checks.
            found[rid] = (snapshot, path.parent, inventory, label)
    return found


def load(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))


def save(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=True, indent=2), encoding='utf-8')


def member_key(member):
    """Workshop identity or captured physical root for local members without an ID."""
    if member.get('stable_id'):
        return member['stable_id']
    if member.get('path'):
        return 'path:' + str(Path(member['path'])).replace('\\', '/').casefold()
    return 'name:' + member['name'].casefold()


def resolve_mods(specs, snapshots):
    result = []
    for spec in specs:
        if isinstance(spec, str):
            spec = {'name': spec}
        if not isinstance(spec, dict) or set(spec) - {'name', 'stable_id', 'symbol_prefix'}:
            raise ValueError('Each mod requires name or stable_id, with an optional symbol_prefix')
        if not (spec.get('name') or spec.get('stable_id')):
            raise ValueError('A mod name or stable_id is required')
        if any(not isinstance(v, str) or not v for v in spec.values()):
            raise ValueError('Mod fields must be nonempty strings; omit unused symbol_prefix')
        matches = {member_key(m): m for snapshot in snapshots.values() for m in snapshot['playset']['members']
                   if (not spec.get('name') or m['name'].casefold() == spec['name'].casefold())
                   and (not spec.get('stable_id') or m['stable_id'] == spec['stable_id'])}
        if len(matches) != 1:
            raise ValueError(f'Mod must resolve to one captured identity: {spec}; found {len(matches)}. Use the exact captured name or stable_id.')
        member = next(iter(matches.values()))
        if any(m['member_key'] == member_key(member) for m in result):
            raise ValueError('Mod selected more than once: ' + member['name'])
        result.append({**spec, 'name': member['name'], 'stable_id': member['stable_id'], 'member_key': member_key(member)})
    return result


def source_inventory(out, snapshots, previous=None):
    combined = {'files': {}, 'providers': {}, 'providers_by_run': {}, 'checked_at_by_run': {},
                'provider_checked_at_by_run': {}, 'evidence_origin_by_run': {}, 'coverage_by_run': {}}
    old_settings = load(previous / 'report-settings.json') if previous else None
    old_source = load(previous / 'source-inventory/report-sources.json') if previous else None
    for label, snapshot in snapshots.items():
        current = load(out / label / 'sources.json')
        origin = 'Fresh source validation for this Run and its captured playset'
        if previous:
            old_label = next((l for l, rid in old_settings['runs'].items() if rid == snapshot['run']['run_id']), None)
            if old_label:
                old_snapshot = load(previous / old_label / 'snapshot.json')
                if old_snapshot['playset'] != snapshot['playset'] or old_snapshot['run']['log_sha256'] != snapshot['run']['log_sha256']:
                    raise ValueError('Prior report input/playset differs for the same Run ID')
                # Reuse only already observed paths; current validation supplies new ones.
                old_providers = old_source['providers_by_run'][old_label]
                needed = {fid for provider in old_providers.values() for fid in provider['candidates']}
                old_files = {fid: old_source['files'][fid] for fid in needed}
                current['files'].update({'prior-' + fid: item for fid, item in old_files.items()})
                current['providers'].update({path: {**provider,
                    'winner': 'prior-' + provider['winner'] if provider['winner'] else None,
                    'candidates': ['prior-' + fid for fid in provider['candidates']]}
                    for path, provider in old_providers.items()})
                origin = 'Prior validation preserved by exact Run ID; new paths freshly validated'
                previous_coverage = old_source['coverage_by_run'][old_label]
                if not previous_coverage['complete']:
                    current['coverage'] = {**current['coverage'], 'complete': False,
                        'issues': [*current['coverage'].get('issues', []), *previous_coverage.get('issues', [])]}
        combined['files'].update({label + '-' + fid: item for fid, item in current['files'].items()})
        providers = {path: {**provider, 'winner': label + '-' + provider['winner'] if provider['winner'] else None,
                           'candidates': [label + '-' + fid for fid in provider['candidates']]}
                     for path, provider in current['providers'].items()}
        combined['providers_by_run'][label] = providers
        combined['providers'].update(providers)
        combined['checked_at_by_run'][label] = current['checked_at']
        times = {path: current['checked_at'] for path in providers}
        if previous and old_label:
            times.update(old_source['provider_checked_at_by_run'][old_label])
        combined['provider_checked_at_by_run'][label] = times
        combined['coverage_by_run'][label] = current['coverage']
        combined['evidence_origin_by_run'][label] = origin
    combined['checked_at'] = max(combined['checked_at_by_run'].values())
    (out / 'source-inventory').mkdir(exist_ok=True)
    save(out / 'source-inventory/report-sources.json', combined)


def build(args):
    from .single_run.command import read_notes
    notes_data = read_notes(args.agent_notes) if args.agent_notes else None
    out = args.output.resolve()
    database = (args.database or config.watcher_settings().database).resolve()
    if args.evidence_report and not args.render_only:
        return build_retained(args)
    if args.render_only:
        if args.run or args.latest is not None or args.prior_report:
            raise ValueError('--render-only uses retained Runs and source evidence; omit selection/source options')
        settings = load(out / 'report-settings.json')
        if args.mod or args.settings or args.file or any(getattr(args, k) is not None for k in LIMITS):
            supplied = load(args.settings) if args.settings else {}
            if not isinstance(supplied, dict) or set(supplied) - {'mods', 'files', 'exclude_latest_zero', 'selection_note', *LIMITS} or not isinstance(supplied.get('mods', []), list):
                raise ValueError('Render-only settings allow mods, files and ranking options')
            snapshots = {label: load(out / label / 'snapshot.json') for label in settings['run_labels']}
            if args.mod or 'mods' in supplied:
                settings['mods'] = resolve_mods([*supplied.get('mods', []), *args.mod], snapshots)
            settings.update(options(args, supplied, settings))
            save(out / 'report-settings.json', settings)
    else:
        supplied = load(args.settings) if args.settings else {}
        if not isinstance(supplied, dict) or set(supplied) - {'runs', 'latest', 'mods', 'files', 'exclude_runs', 'exclude_crashes', 'exclude_latest_zero', 'selection_note', *LIMITS}:
            raise ValueError('Unknown report settings key')
        ranking = options(args, supplied)
        selected = args.run or supplied.get('runs')
        latest = args.latest if args.latest is not None else supplied.get('latest')
        if selected and latest is not None:
            raise ValueError('Choose explicit runs or latest, not both')
        if selected is not None and (not isinstance(selected, list) or not selected or
                any(not isinstance(r, str) for r in selected) or len(set(selected)) != len(selected)):
            raise ValueError('runs must be a nonempty list of distinct Run IDs')
        if not selected:
            latest = 5 if latest is None else latest
            if type(latest) is not int or latest < 1:
                raise ValueError('latest must be a positive integer')
        specs = supplied.get('mods', [])
        if not isinstance(specs, list):
            raise ValueError('mods must be a list')
        specs = [*specs, *args.mod]
        client = HandlerClient(database, access=args.handler_access)
        def read(operation, **kwargs):
            reply = client.result(client.submit(operation, kwargs), timeout=120)
            if reply.status != COMPLETED:
                raise RuntimeError(f'{operation}: {reply}')
            return reply.value
        runs, excluded = choose_runs(read('list_runs'), selected, latest,
            [*supplied.get('exclude_runs', []), *args.exclude_run], args.exclude_crashes or supplied.get('exclude_crashes', False))
        if not runs:
            raise ValueError('No stored Runs available')
        # Validate mod input against public playsets before creating report artifacts.
        previews = {f'R{i}': {'playset': read('read_playset', run_id=run['run_id'])}
                    for i, run in enumerate(runs, 1)}
        mods = resolve_mods(specs, previews)
        if out.exists():
            raise ValueError('Output directory already exists; choose a new directory or --render-only')
        out.mkdir(parents=True)
        snapshots = {}
        for index, run in enumerate(runs, 1):
            label, rid = f'R{index}', run['run_id']
            work = out / label
            work.mkdir()
            for script in ('collect.py', 'analyze.py'):
                run_stage(HERE / 'single_run' / script, out, work=work, run_id=rid, database=database, access=args.handler_access)
            snapshot = load(work / 'snapshot.json')
            snapshots[label] = snapshot
            paths = sorted({ref['path'] for case in load(work / 'all-cases.json').values() for ref in case['references']} | set(ranking['files']))
            save(work / 'selection.json', {'run': run, 'top20': [{'id': 'ALL', 'cases': [],
                'locations': [{'path': p, 'line': None} for p in paths]}], 'top5_syntax': []})
            run_stage(HERE / 'single_run/validate_sources.py', out, work=work, run_id=rid, database=database, access=args.handler_access)
            for operation, key in [('get_run', 'run'), ('read_diagnostics', 'records'), ('read_playset', 'playset')]:
                if read(operation, run_id=rid) != snapshot[key]:
                    raise RuntimeError('Stored evidence changed during reporting: ' + rid)
        source_inventory(out, snapshots, args.prior_report.resolve() if args.prior_report else None)
        settings = {'run_labels': list(snapshots), 'runs': {l:s['run']['run_id'] for l,s in snapshots.items()},
                    'mods': mods, 'selection': {'runs': selected, 'latest': latest},
                    'excluded_runs': excluded, **ranking,
                    'evidence_mode': 'Fresh public-handler export',
                    'created_at': datetime.now(timezone.utc).isoformat()}
        save(out / 'report-settings.json', settings)
        save(out / 'stored-state-verification.json', {'status': 'passed', 'runs': settings['runs'],
             'run_playset_diagnostics_unchanged': True})
    return finish_package(out, settings, notes_data)


def finish_package(out, settings, notes_data=None):
    if notes_data is not None:
        save(out / 'agent-notes.json', notes_data)
    run_stage(HERE / 'window_render.py', out, arguments=[out])
    (out / 'README.txt').write_text(
        'Read report.html first: overall diagnostics, whole-mod counts, files and syntax files.\n'
        'supplement.html contains requested mod/file detail; review-appendix.html contains each native message once.\n'
        'Each HTML has embedded styles/scripts and can open alone; send all three for cross-report links.\n'
        'The JSON exports preserve full records, identities, per-run counts and source paths.\n'
        'Native review emissions are separate from stored ranking counts. EDGY overrides retain EDGY attribution.\n'
        'Evidence: '+settings.get('evidence_mode', 'Public-handler exports')+'\n'
        'Runs: '+', '.join(settings['runs'].values())+'\n'
        'Excluded: '+', '.join(r['run_id'] for r in settings.get('excluded_runs', []))+'\n'
        'report-settings.json records the exact configuration.\n', encoding='utf-8')
    with zipfile.ZipFile(out / 'reports.zip', 'w', zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(out.rglob('*')):
            if path.is_file() and path.suffix != '.zip' and 'logs' not in path.relative_to(out).parts:
                archive.write(path, path.relative_to(out))
    return {'runs': settings['runs'], 'report': str(out / 'report.html'),
            'supplement': str(out / 'supplement.html'), 'review': str(out / 'review-appendix.html'),
            'archive': str(out / 'reports.zip')}


def build_retained(args):
    from .single_run.command import read_notes
    notes_data = read_notes(args.agent_notes) if args.agent_notes else None
    supplied = load(args.settings) if args.settings else {}
    if not isinstance(supplied, dict) or set(supplied) - {'runs', 'latest', 'mods', 'files', 'exclude_runs', 'exclude_crashes', 'exclude_latest_zero', 'selection_note', *LIMITS}:
        raise ValueError('Unknown report settings key')
    ranking = options(args, supplied)
    found = retained_inputs(args.evidence_report)
    selected = args.run or supplied.get('runs')
    latest = args.latest if args.latest is not None else supplied.get('latest')
    if selected and latest is not None:
        raise ValueError('Choose runs or latest')
    if selected is not None and (not isinstance(selected, list) or not selected or len(set(selected)) != len(selected)):
        raise ValueError('runs must be a nonempty list of distinct IDs')
    latest = 5 if latest is None else latest
    if type(latest) is not int or latest < 1:
        raise ValueError('latest must be a positive integer')
    runs, excluded = choose_runs([item[0]['run'] for item in found.values()], selected, latest,
        [*supplied.get('exclude_runs', []), *args.exclude_run], args.exclude_crashes or supplied.get('exclude_crashes', False))
    if not runs:
        raise ValueError('No retained Runs selected')
    snapshots = {f'R{i}': found[r['run_id']][0] for i, r in enumerate(runs, 1)}
    mods = resolve_mods([*supplied.get('mods', []), *args.mod], snapshots)
    out = args.output.resolve()
    if out.exists():
        raise ValueError('Output directory already exists')
    out.mkdir(parents=True)
    source = {'files': {}, 'providers': {}, 'providers_by_run': {}, 'checked_at_by_run': {},
              'provider_checked_at_by_run': {}, 'evidence_origin_by_run': {}, 'coverage_by_run': {}}
    for label, snapshot in snapshots.items():
        rid = snapshot['run']['run_id']
        _, directory, previous, old_label = found[rid]
        work = out / label
        work.mkdir()
        for name in ['snapshot.json', 'review-log.bin', 'review-manifest.json']:
            original = directory / name
            if not original.exists() and name.startswith('review-'):
                original = Path(snapshot['review_paths']['log_reference' if name == 'review-log.bin' else 'manifest_reference'])
            shutil.copyfile(original, work / name)
        run_stage(HERE / 'single_run/analyze.py', out, work=work, run_id=rid)
        providers = previous['providers_by_run'][old_label]
        needed = {fid for p in providers.values() for fid in p['candidates']}
        source['files'].update({label+'-'+fid: previous['files'][fid] for fid in needed})
        source['providers_by_run'][label] = {p: {**v, 'winner': label+'-'+v['winner'] if v['winner'] else None,
            'candidates': [label+'-'+fid for fid in v['candidates']]} for p, v in providers.items()}
        source['providers'].update(source['providers_by_run'][label])
        source['checked_at_by_run'][label] = previous['checked_at_by_run'][old_label]
        source['provider_checked_at_by_run'][label] = previous['provider_checked_at_by_run'][old_label]
        source['evidence_origin_by_run'][label] = 'Retained source validation from '+str(directory)
        coverage = previous.get('coverage_by_run', {}).get(old_label, previous.get('coverage', {'complete': False, 'issues': ['Coverage absent from retained export']}))
        source['coverage_by_run'][label] = {k:coverage[k] for k in ('complete','issues') if k in coverage}
    source['checked_at'] = max(source['checked_at_by_run'].values())
    (out / 'source-inventory').mkdir()
    save(out / 'source-inventory/report-sources.json', source)
    settings = {'run_labels': list(snapshots), 'runs': {l:s['run']['run_id'] for l,s in snapshots.items()},
        'mods': mods, **ranking, 'selection': {'runs': selected, 'latest': latest}, 'excluded_runs': excluded,
        'evidence_mode': 'Retained public-handler exports; no live freshness check',
        'evidence_reports': [str(p.resolve()) for p in args.evidence_report], 'created_at': datetime.now(timezone.utc).isoformat()}
    save(out / 'report-settings.json', settings)
    return finish_package(out, settings, notes_data)


def cmd_report_window(args):
    try:
        result = build(args)
    except (OSError, ValueError, RuntimeError, LookupError) as exc:
        print(f'ERROR [report-window]: {exc}', file=sys.stderr)
        return 2 if isinstance(exc, ValueError) else 1
    print(json.dumps(result, indent=2))
    return 0


def register_common(parser, *, output_required=True):
    for key, default in LIMITS.items():
        parser.add_argument('--'+key.replace('_', '-'), type=int, help=f'Ranking size; default {default}; 0 omits it.')
    parser.add_argument('--file', action='append', default=[], help='Exact game-relative file path for a complete addendum; repeatable.')
    parser.add_argument('--evidence-report', type=Path, action='append', default=[], help='Offline input from existing public-handler report exports; repeat in oldest-to-newest validation order.')
    parser.add_argument('--mod', action='append', default=[], help='Exact captured mod name, case-insensitive; repeat for addendums.')
    parser.add_argument('--settings', type=Path, help='JSON ranking limits, mods with optional symbol_prefix and files; window also accepts runs/latest/exclusions.')
    parser.add_argument('--prior-report', type=Path, help='Prior window output; retain source evidence by identical Run ID/playset.')
    parser.add_argument('--output', type=Path, required=output_required, help='New output directory; single defaults to a timestamped directory under runtime/reports.')
    parser.add_argument('--database', type=Path)
    parser.add_argument('--handler-access', choices=('control', 'reporting'), default='reporting')
    parser.add_argument('--render-only', action='store_true', help='Render retained evidence without handler/source reads.')
    parser.add_argument('--agent-notes', type=Path, help='JSON with plain-text author, summary, findings, follow_up and caveats.')


def register(parser):
    register_common(parser)
    parser.add_argument('--exclude-run', action='append', default=[], help='Explicit Run exclusion; repeatable. Latest selection backfills older Runs.')
    parser.add_argument('--exclude-crashes', action='store_true', help='Exclude Runs marked as crashes in stored capture facts.')
    parser.add_argument('--run', action='append', help='Run ID; repeat to select a window in ingestion order.')
    parser.add_argument('--latest', type=int, help='Latest N completed ingestions across packages; default 5.')
    parser.set_defaults(func=cmd_report_window)
