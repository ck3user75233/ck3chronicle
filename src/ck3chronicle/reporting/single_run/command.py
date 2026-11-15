"""One-Run entry point for the shared file-focused reporting workflow."""
from argparse import Namespace
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import sys

from ... import config

HERE = Path(__file__).resolve().parent
NOTE_FIELDS = {'author', 'summary', 'findings', 'follow_up', 'caveats'}


def read_notes(path):
    value = json.loads(path.read_text(encoding='utf-8-sig'))
    if (not isinstance(value, dict) or set(value) - NOTE_FIELDS or
            any(not isinstance(v, str) for v in value.values())):
        raise ValueError('Agent notes must be an object of plain-text strings: '
                         'author, summary, findings, follow_up, caveats.')
    return value


def render_legacy(args, out):
    """Keep saved diagnostic-first exports readable; new builds use file rankings."""
    from ..stages import run_stage
    evidence = json.loads((out / 'file-analysis.json').read_text(encoding='utf-8'))
    rid = evidence['runs']['R1']['run_id']
    if args.run != 'latest' and args.run != rid:
        raise ValueError('Requested Run ID differs from the existing report')
    if args.settings or args.mod or args.file or args.evidence_report or args.prior_report or any(
            getattr(args, key) is not None for key in ('top_diagnostics', 'top_mods', 'top_files', 'top_syntax')):
        raise ValueError('Legacy exports support commentary re-rendering only; build a new file-focused report for ranking or addendum changes')
    if not (out / 'R1/template-displays.json').is_file():
        raise ValueError('This older export lacks template evidence; rebuild it with report-single')
    if args.agent_notes:
        (out / 'agent-notes.json').write_text(json.dumps(read_notes(args.agent_notes), indent=2), encoding='utf-8')
    run_stage(HERE / 'render_files.py', out, arguments=[out])
    return {'run_id': rid, 'report': str(out / 'report.html'),
            'agent_report': str(out / 'agent-report.json'), 'layout': 'legacy diagnostic-first export'}


def build(args):
    from .. import window
    if args.run != 'latest' and not re.fullmatch(r'\d{8}-[A-Z0-9]+', args.run):
        raise ValueError('Expected a full Run ID or latest')
    if args.render_only and not args.output:
        raise ValueError('--render-only requires --output with an existing report directory')
    stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
    out = (args.output or config.ROOT_CK3CHRONICLE / 'reports' /
           f'single-run-{args.run}-{stamp}').resolve()
    if args.render_only and not (out / 'report-settings.json').is_file() and (out / 'file-analysis.json').is_file():
        return render_legacy(args, out)
    if args.settings:
        supplied = window.load(args.settings)
        if not isinstance(supplied, dict) or set(supplied) & {'runs', 'latest', 'exclude_runs', 'exclude_crashes'}:
            raise ValueError('Single-run settings contain rankings/mods/files; select the Run with the positional RUN_ID or latest')
    if args.render_only:
        saved = window.load(out / 'report-settings.json')['runs']
        if len(saved) != 1 or (args.run != 'latest' and args.run not in saved.values()):
            raise ValueError('Requested Run ID differs from the existing single-run report')
    selected = None if args.run == 'latest' or args.render_only else [args.run]
    result = window.build(Namespace(**{**vars(args), 'output': out, 'run': selected,
        'latest': 1 if args.run == 'latest' and not args.render_only else None,
        'exclude_run': [], 'exclude_crashes': False}))
    return {**result, 'run_id': next(iter(result['runs'].values()))}


def cmd_report_single(args):
    try:
        result = build(args)
    except (OSError, RuntimeError, ValueError, LookupError, EOFError) as exc:
        print(f'ERROR [report-single]: {exc}', file=sys.stderr)
        return 2 if isinstance(exc, ValueError) else 1
    print(json.dumps(result, ensure_ascii=True, indent=2))
    return 0


def register(parser):
    from ..window import register_common
    register_common(parser, output_required=False)
    parser.add_argument('run', nargs='?', default='latest', help='Run ID; default latest ingestion across stored packages. File-focused rankings: 5 diagnostics, 3 whole mods, 20 files, 5 syntax files.')
    parser.set_defaults(func=cmd_report_single)
