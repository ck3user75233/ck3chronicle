"""Reconcile report exports with genuine public-handler records; never ingest.

Run with the receiving application's Python. No invented records or mock client.
Unrepresented field forms are listed, not fabricated to complete coverage.
"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import sys

import importlib.util
import ck3chronicle
reporting_root = Path(__file__).resolve().parents[2] / 'src/ck3chronicle/reporting'
spec = importlib.util.spec_from_file_location('ck3chronicle.reporting', reporting_root / '__init__.py', submodule_search_locations=[str(reporting_root)])
consumer = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = consumer
ck3chronicle.reporting = consumer
spec.loader.exec_module(consumer)

from ck3chronicle import config
from ck3chronicle.pipeline.contracts import render
from ck3chronicle.pipeline.request_handler import HandlerClient, COMPLETED
from ck3chronicle.reporting.analysis import DiagnosticAnalysis
from ck3chronicle.reporting.evidence import typed_fields
from ck3chronicle.reporting.presets import build_query
from ck3chronicle.reporting.syntax import SYNTAX_CONDITIONS, TRIAGE_CONDITIONS
from ck3chronicle.reporting.window import member_key


def load(path):
    return json.loads(Path(path).read_bytes())


def verify(args):
    config.configure(args.config)
    client = HandlerClient(config.watcher_settings().database, access=args.handler_access)
    def read(operation, **kw):
        result = client.result(client.submit(operation, kw), timeout=120)
        assert result.status == COMPLETED, (operation, result)
        return result.value
    output = {'reports': [], 'field_inventory': {}, 'status': 'passed'}
    inventory = Counter()
    for directory in args.report:
        exported = load(directory / 'stored-records.json')
        item = {'directory': str(directory.resolve()), 'runs': []}
        for label, stored in exported.items():
            snapshot = load(directory / label / 'snapshot.json')
            rid = snapshot['run']['run_id']
            rows = read('read_diagnostics', run_id=rid)
            assert read('get_run', run_id=rid) == snapshot['run']
            assert read('read_playset', run_id=rid) == snapshot['playset']
            assert rows == snapshot['records']
            restored = [{**{k:v for k,v in record.items() if k != 'definition_ref'},
                         'definition': stored['definitions'][record['definition_ref']]}
                        for record in stored['records']]
            assert restored == rows
            assert len(rows) == snapshot['run']['counters']['aggregated_records']
            assert sum(row['occurrence_count'] for row in rows) == snapshot['run']['counters']['eligible_occurrences']
            cases = load(directory / label / 'all-cases.json')
            for row in rows:
                assert cases[f'C{row["ordinal"]}']['message'] == render(row['definition'], row['values'])
                for field in typed_fields(row):
                    inventory[field['type']] += 1
                    raw = field.get('raw_value', field['value'])
                    if field['present']:
                        start, end = field['source_span']
                        assert end-start == len(raw.encode('utf-8', errors='surrogateescape'))
                    inventory['present_null'] += field['present'] and field['value'] is None
                    inventory['absent'] += not field['present']
                    inventory['single_space_null'] += field.get('raw_value') == ' '
                    inventory['blank_key'] += field['type']=='KEY' and field['present'] and field['value'] is None
            engine = DiagnosticAnalysis(client)
            syntax = engine.investigate(rid, package_id=snapshot['run']['lineage']['package_id'],
                query=build_query('syntax', {}, limit=len(rows), no_history=True)).to_dict()
            wanted = [row for row in rows if any(row['definition']['source_family']==family and
                text.casefold() in render(row['definition'],row['values']).casefold() for family,text in SYNTAX_CONDITIONS)]
            assert {x['stored_record']['ordinal'] for x in syntax['records']} == {x['ordinal'] for x in wanted}
            assert syntax['totals']['occurrences'] == sum(x['occurrence_count'] for x in wanted)
            # Exercise each represented role with an actual stored value, including NULL spelling.
            witnesses = {}
            for row in rows:
                for field in typed_fields(row):
                    if field['type'] in {'PARAM','KEY','ID','VALUE'}:
                        key = field['type'] + ('_null' if field['present'] and field['value'] is None else '_absent' if not field['present'] else '')
                        witnesses.setdefault(key, {k:field[k] for k in ('type','value','present','raw_value') if k in field})
            checks = {}
            for key, predicate in witnesses.items():
                query = {'refinement': {'bindings': [predicate]}, 'analytics': {'history':False,'include_absent':False}, 'display': {'limit':len(rows)}}
                result = engine.investigate(rid, package_id=snapshot['run']['lineage']['package_id'], query=query).to_dict()
                expected = [row for row in rows if any(all(field.get(k)==v for k,v in predicate.items()) for field in typed_fields(row))]
                assert {r['stored_record']['ordinal'] for r in result['records']} == {r['ordinal'] for r in expected}
                checks[key] = len(expected)
            raw = (directory / label / 'review-log.bin').read_bytes()
            manifest = load(directory / label / 'review-manifest.json')
            assert hashlib.sha256(raw).hexdigest() == snapshot['review']['log_sha256'] == manifest['log_sha256']
            native = [c for c in cases.values() if c['kind']=='native_review']
            assert sum(c['count'] for c in native) == len(manifest['emissions']) == snapshot['run']['counters']['review_emissions']
            for emission in manifest['emissions']:
                start,end = emission['shard_span']; header_length=emission['header_span'][1]-emission['header_span'][0]
                body=raw[start+header_length:end].decode('utf-8',errors='surrogateescape')
                assert any(c['message']==body and emission['ordinal'] in c['emissions'] for c in native)
            item['runs'].append({'run_id':rid,'records':len(rows),'occurrences':sum(r['occurrence_count'] for r in rows),
                'syntax_records':len(wanted),'syntax_occurrences':syntax['totals']['occurrences'],
                'review_emissions':len(manifest['emissions']),'typed_queries':checks})
        if (directory / 'report-settings.json').exists():
            summary=load(directory/'summary.json')
            case_cache={label:load(directory/label/'all-cases.json') for label in exported}
            assert summary['stored_counts']==[r['occurrences'] for r in item['runs']]
            assert summary['review_counts']==[r['review_emissions'] for r in item['runs']]
            for row in summary['top20'] + summary['resolution_review'] + summary['syntax']:
                counts=[]
                for label in exported:
                    cases=case_cache[label]
                    chosen=[c for c in cases.values() if c['kind']=='classified' and row['path'] in {r['path'] for r in c['references']}]
                    if row in summary['syntax']:
                        records={r['ordinal']:r for r in load(directory/label/'snapshot.json')['records']}
                        chosen=[c for c in chosen if any(records[c['ordinal']]['definition']['source_family']==family and text.casefold() in c['message'].casefold() for family,text in SYNTAX_CONDITIONS+TRIAGE_CONDITIONS)]
                    counts.append(sum(c['count'] for c in chosen))
                assert row['counts']==counts, (row['path'],row['counts'],counts)
            item['file_rankings_reconciled']=True
            settings=load(directory/'report-settings.json')
            sources=load(directory/'source-inventory/report-sources.json')
            item['mod_addendums']=[]
            for mod in settings['mods']:
                stored_counts, review_counts=[], []
                for label in exported:
                    paths={path for path,provider in sources['providers_by_run'][label].items()
                           if any(member_key({'stable_id':sources['files'][fid]['stable_id'],
                               'path':sources['files'][fid]['mod_root'],'name':sources['files'][fid]['mod']})==mod['member_key']
                               for fid in provider['candidates'])}
                    chosen=[c for c in case_cache[label].values() if paths & {r['path'] for r in c['references']}]
                    stored_counts.append(sum(c['count'] for c in chosen if c['kind']=='classified'
                                             and 'should be in utf8-bom encoding' not in c['message'].lower()))
                    review_counts.append(sum(c['count'] for c in chosen if c['kind']=='native_review'))
                actual=next(m for m in summary['mods'] if m['name']==mod['name'])
                assert actual['counts']==stored_counts and actual['review_counts']==review_counts
                item['mod_addendums'].append({'mod':mod['name'],'stored':stored_counts,'review':review_counts})
        output['reports'].append(item)
    output['field_inventory']=dict(inventory)
    output['unrepresented']=[key for key in ('single_space_null','blank_key','absent','ID','VALUE') if not inventory[key]]
    args.output.write_text(json.dumps(output,indent=2),encoding='utf-8')


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config',type=Path,required=True)
    parser.add_argument('--report',type=Path,action='append',required=True)
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--handler-access',choices=('control','reporting'),default='reporting')
    verify(parser.parse_args())
