"""Reconcile configurable rankings against retained genuine public-handler exports.

This is offline verification, not a fresh database/latest-run check.
Invoke using the same installed application's Python -I -B as run.py.
"""
import argparse
from collections import defaultdict
import hashlib
import importlib.util
import json
from pathlib import Path
import ck3chronicle
import sys

root = Path(__file__).resolve().parents[2] / 'src/ck3chronicle/reporting'
spec = importlib.util.spec_from_file_location('ck3chronicle.reporting', root/'__init__.py', submodule_search_locations=[str(root)])
consumer = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = consumer
ck3chronicle.reporting = consumer
spec.loader.exec_module(consumer)
from ck3chronicle.pipeline.contracts import render
from ck3chronicle.reporting.window import member_key


def load(path):
    return json.loads(path.read_bytes())


def verify(directory):
    settings = load(directory/'report-settings.json')
    labels = settings['run_labels']
    report = load(directory/'report.json')
    supplement = load(directory/'supplement.json')
    source = load(directory/'source-inventory/report-sources.json')
    archive = load(directory/'stored-records.json')
    cases, files, groups, mods = {}, defaultdict(set), defaultdict(set), defaultdict(set)
    syntax = set()
    for label in labels:
        snapshot = load(directory/label/'snapshot.json')
        restored = [{**{k:v for k,v in r.items() if k != 'definition_ref'}, 'definition':archive[label]['definitions'][r['definition_ref']]} for r in archive[label]['records']]
        assert restored == snapshot['records']
        rows = {r['ordinal']:r for r in restored}
        raw = (directory/label/'review-log.bin').read_bytes()
        manifest = load(directory/label/'review-manifest.json')
        assert hashlib.sha256(raw).hexdigest() == snapshot['review']['log_sha256'] == manifest['log_sha256']
        assert manifest['input_log_sha256'] == snapshot['run']['log_sha256']
        assert len(manifest['emissions']) == snapshot['run']['counters']['review_emissions']
        for cid, case in load(directory/label/'all-cases.json').items():
            if case['kind'] != 'classified': continue
            identifier = label+':'+cid
            row = rows[case['ordinal']]
            assert case['message'] == render(row['definition'], row['values'])
            assert case['count'] == row['occurrence_count']
            cases[identifier] = (label, case)
            groups[case['group']].add(identifier)
            for path in {ref['path'].replace('\\','/') for ref in case['references']}:
                files[path].add(identifier)
                winner = source['providers_by_run'][label].get(path, {}).get('winner')
                if winner:
                    item = source['files'][winner]
                    if item['stable_id'] != 'ck3:1158310':
                        key = member_key({'stable_id':item['stable_id'], 'path':item['mod_root'], 'name':item['mod']})
                        mods[key].add(identifier)
        syntax.update(label+':'+cid for entry in load(directory/label/'all-syntax-files.json') for cid in entry['cases'] if cid.startswith('C'))
        assert sum(c['count'] for l,c in cases.values() if l == label) == snapshot['run']['counters']['eligible_occurrences']

    def counts(ids):
        return [sum(cases[cid][1]['count'] for cid in ids if cases[cid][0] == l) for l in labels]
    def total(ids): return sum(counts(ids))
    def ranking(mapping, limit): return sorted(mapping, key=lambda key:(-total(mapping[key]),key))[:limit]
    inventory = report['inventory']
    assert [r['group'] for r in inventory['top_diagnostics']] == ranking(groups, settings['top_diagnostics'])
    assert [r['member_key'] for r in inventory['top_mods']] == ranking(mods, settings['top_mods'])
    for rows, mapping, key in [(inventory['top_diagnostics'],groups,'group'),(inventory['top_mods'],mods,'member_key')]:
        for row in rows:
            assert set(row['cases']) == mapping[row[key]]
            assert row['counts'] == counts(mapping[row[key]])
    top = settings['top_files']
    watch = set(ranking(files, top))
    for i in range(len(labels)-1):
        watch.update(p for p in sorted(files,key=lambda p:(-counts(files[p])[i],p))[:top] if counts(files[p])[i])
    watch = {p for p in watch if counts(files[p])[-1] == 0} if settings['exclude_latest_zero'] else set()
    expected = ranking({p:ids for p,ids in files.items() if p not in watch}, top)
    assert [r['path'] for r in inventory['top_files']] == expected
    assert {r['path'] for r in inventory['resolution_review']} == watch
    syn_files = {p:ids&syntax for p,ids in files.items() if ids&syntax}
    assert [r['path'] for r in inventory['top_syntax_files']] == ranking(syn_files, settings['top_syntax'])
    # Ranked syntax counts remain syntax-only, but every selected file carries
    # its entire genuine inventory so lower-volume problems remain actionable.
    for section, mapping in [('top_files', files), ('resolution_review', files), ('top_syntax_files', syn_files)]:
        for row in inventory[section]:
            assert set(row['cases']) == mapping[row['path']]
            assert row['counts'] == counts(mapping[row['path']])
            assert row['count'] == total(mapping[row['path']])
            assert set(row['whole_file_cases']) == files[row['path']]
            assert row['whole_file_counts'] == counts(files[row['path']])
            assert row['whole_file_count'] == total(files[row['path']])
    for dataset in (report, supplement):
        for variant in dataset['variants'].values():
            assert variant['counts'] == counts(variant['cases'])
            for cid in variant['cases']:
                assert variant['message'] == cases[cid][1]['message']
        for section in dataset['inventory'].get('sections', []):
            if section['kind'] != 'provider': continue
            wanted = member_key(section['winning_mod']) if section['winning_mod'] else None
            for cid in section['cases']:
                label, case = cases[cid]
                matched = set(section['paths_by_run'][label]) & {r['path'] for r in case['references']}
                assert matched
                for path in matched:
                    fid = source['providers_by_run'][label][path]['winner']
                    item = source['files'][fid] if fid else None
                    actual = member_key({'stable_id':item['stable_id'],'path':item['mod_root'],'name':item['mod']}) if item else None
                    assert actual == wanted
    excluded = {r['run_id'] for r in settings['excluded_runs']}
    assert not excluded & set(settings['runs'].values())
    return {'status':'passed', 'scope':'retained genuine exports; no live freshness verification',
        'runs':settings['runs'], 'stored_records':len(cases), 'stored_occurrences':total(cases),
        'ranking_and_override_attribution_reconciled':True}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('report', type=Path)
    args = parser.parse_args()
    result = verify(args.report)
    (args.report/'ranking-verification.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result,indent=2))
