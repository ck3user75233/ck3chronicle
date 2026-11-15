"""Stored diagnostic rankings, separately counted native evidence, source validation.

Inputs are authenticated public-handler exports and the owning SourceSearch output.
No model replay, source-script interpretation, or database writes.
"""
from collections import defaultdict
from datetime import datetime, timedelta, timezone
import hashlib
import html
import json
from pathlib import Path
import posixpath
import re
import sys

BASE = Path(sys.argv[1]).resolve()
SETTINGS = json.loads((BASE/'report-settings.json').read_text(encoding='utf-8'))
LABELS = SETTINGS['run_labels']
TOP_FILES = SETTINGS.get('top_files', 20)
TOP_SYNTAX = SETTINGS.get('top_syntax', 5)
TOP_DIAGNOSTICS = SETTINGS.get('top_diagnostics', 5)
TOP_MODS = SETTINGS.get('top_mods', 3)
load = lambda p: json.loads(p.read_text(encoding='utf-8'))
def save(name, data):
    (BASE/name).write_text(json.dumps(data, ensure_ascii=True, sort_keys=True, separators=(',', ':')), encoding='utf-8')
def esc(value):
    return html.escape(str(value).encode('utf-8', 'backslashreplace').decode('utf-8').replace('\x15', r'\x15'))
def local(value):
    return datetime.fromisoformat(value).astimezone(timezone(timedelta(hours=8))).strftime('%d %b %Y %H:%M:%S HKT')
def norm(value):
    return posixpath.normpath(value.replace('\\', '/'))
def canonical(body):
    return body
def compact_evidence(entries):
    ordinals = sorted(e['ordinal'] for e in entries)
    assert len(set(ordinals))==len(ordinals)
    ranges = []
    for ordinal in ordinals:
        if ranges and ordinal==ranges[-1][1]+1: ranges[-1][1]=ordinal
        else: ranges.append([ordinal,ordinal])
    return {'count':len(entries),'emission_ordinal_ranges_inclusive':ranges,
            'first':entries[0] if entries else None,'last':entries[-1] if entries else None,
            'full_evidence_sha256':hashlib.sha256(json.dumps(entries,ensure_ascii=True,sort_keys=True,separators=(',',':')).encode()).hexdigest()}
def table(headers, rows):
    cls = ' class="with-source"' if 'source' in headers[-1].lower() else ''
    return '<div class="scroll"><table'+cls+'><thead><tr>'+''.join('<th>'+esc(h)+'</th>' for h in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+str(x)+'</td>' for x in row)+'</tr>' for row in rows)+'</tbody></table></div>'
def details(identifier, title, body, cls=''):
    return '<details id="'+identifier+'" class="'+cls+'"><summary>'+title+'</summary><div class="body">'+body+'</div></details>'
def nums(values):
    return [f'{v:,}' for v in values]

from ck3chronicle.reporting.analysis import template_text
from ck3chronicle.reporting.window import member_key
def file_member_key(item):
    return member_key({"stable_id":item["stable_id"],"path":item["mod_root"],"name":item["mod"]})
from ck3chronicle.reporting.evidence import definition_key, stored_export, typed_fields, review_bodies

snapshots = {label: load(BASE/label/'snapshot.json') for label in LABELS}
runs = {label:s['run'] for label,s in snapshots.items()}
source = load(BASE/'source-inventory/report-sources.json')
save('stored-records.json',{label:stored_export(snap['records']) for label,snap in snapshots.items()})
save('review-evidence.json',{label:review_bodies(snap,BASE/label) for label,snap in snapshots.items()})
cases, native_cases, templates, definitions = {}, {}, {}, {}
syntax_cases, native_syntax = set(), set()
for label in LABELS:
    snap = snapshots[label]
    for r in snap['records']:
        ref=definition_key(r['definition'])
        definition=r['definition']
        if ref in definitions: assert definitions[ref]==definition
        definitions[ref]=definition
        templates[ref]=template_text(definition)
    records = {f'C{r["ordinal"]}':r for r in snap['records']}
    raw_cases = load(BASE/label/'all-cases.json')
    syn = set(load(BASE/label/'analysis.json')['syntax_unlocated_cases'])
    syn.update(cid for f in load(BASE/label/'all-syntax-files.json') for cid in f['cases'])
    for cid,c in raw_cases.items():
        refs = [{**r,'path':norm(r['path'])} for r in c['references']]
        c = {**c,'id':label+':'+cid,'run':label,'references':refs,'paths':sorted({r['path'] for r in refs})}
        if c['kind']=='classified':
            record = records[cid]
            c['fields'] = typed_fields(record)
            c['values'] = record['values']
            c['provenance'] = record['provenance']
            c['template_ref'] = definition_key(record['definition'])
            c['emission_ordinals'] = record['provenance']['emission_ordinals']
            cases[c['id']] = c
            if cid in syn: syntax_cases.add(c['id'])
        else:
            native_cases[c['id']] = c
            if cid in syn: native_syntax.add(c['id'])
    assert sum(c['count'] for c in cases.values() if c['run']==label)==snap['run']['counters']['eligible_occurrences']

def counts(ids):
    result = [0]*len(LABELS)
    for cid in set(ids): result[LABELS.index(cases[cid]['run'])] += cases[cid]['count']
    return result
def total(ids): return sum(counts(ids))

# Exact complete stored records are shared in JSON, not broadened by template-only links.
variants, signatures, case_variant = {}, {}, {}
for cid,c in sorted(cases.items()):
    fields = {k:c.get(k) for k in ['message','references','source_tag','template_ref','fields','values','match_status']}
    signature = json.dumps(fields,sort_keys=True)
    if signature not in signatures:
        did = f'D{len(variants)+1:04}'
        signatures[signature] = did
        variants[did] = {**fields,'cases':[],'provenance':{}}
    did = signatures[signature]
    variants[did]['cases'].append(cid)
    variants[did]['provenance'][cid] = {k:c[k] for k in ['count','ordinal','identity_digest','emission_ordinals','provenance']}
    case_variant[cid] = did
for v in variants.values(): v['counts'] = counts(v['cases'])

# Deduplicate the full shard body, never its template or first line. Keep every
# original emission ordinal, source tag, hash and per-run repeat count.
review_by_body = {}
for label,snap in snapshots.items():
    raw = (BASE/label/'review-log.bin').read_bytes()
    manifest = load((BASE/label/'review-manifest.json'))
    assert hashlib.sha256(raw).hexdigest()==snap['review']['log_sha256']==manifest['log_sha256']
    assert manifest['input_log_sha256']==snap['run']['log_sha256']
    local_native = {canonical(c['message']):c for c in native_cases.values() if c['run']==label}
    seen = 0
    for em in manifest['emissions']:
        start,end = em['shard_span']
        header_len = em['header_span'][1]-em['header_span'][0]
        header = raw[start:start+header_len].decode('utf-8',errors='surrogateescape')
        body = raw[start+header_len:end].decode('utf-8',errors='surrogateescape')
        key = canonical(body)
        entry = review_by_body.setdefault(key,{'message':key,'counts':[0]*len(LABELS),'references':[], 'evidence':{l:[] for l in LABELS},'source_tags':set(),'syntax':False})
        entry['counts'][LABELS.index(label)] += 1
        entry['source_tags'].add(header.split('][',2)[-1].rstrip(']: \r\n'))
        entry['evidence'][label].append({'ordinal':em['ordinal'],'shard_span':[start,end], 'header':header,'sha256':hashlib.sha256(raw[start:end]).hexdigest()})
        c = local_native[key]
        for ref in c['references']:
            if ref not in entry['references']: entry['references'].append(ref)
        entry['syntax'] |= c['id'] in native_syntax
        seen += 1
    assert seen==snap['run']['counters']['review_emissions']
reviews = {}
for i,key in enumerate(sorted(review_by_body,key=lambda k:(-sum(review_by_body[k]['counts']),k)),1):
    entry = review_by_body[key]
    entry['source_tags'] = sorted(entry['source_tags'])
    entry['evidence'] = {label:compact_evidence(items) for label,items in entry['evidence'].items()}
    entry['paths'] = sorted({r['path'] for r in entry['references']})
    entry['id'] = f'Q{i:04}'
    reviews[entry['id']] = entry

file_cases, file_review = defaultdict(set), defaultdict(set)
for cid,c in cases.items():
    for path in c['paths']: file_cases[path].add(cid)
for qid,q in reviews.items():
    for path in q['paths']: file_review[path].add(qid)
assert set(file_cases)|set(file_review) <= set(source['providers'])

def review_counts(qids, run_selection=None):
    return [sum(reviews[qid]['counts'][i] for qid in set(qids) if run_selection is None or LABELS[i] in run_selection.get(qid,[])) for i in range(len(LABELS))]
def rank(paths, index=None):
    return sorted(paths,key=lambda p:(-(total(file_cases[p]) if index is None else counts(file_cases[p])[index]),p))
ranked = rank(file_cases)
prior_top = set(ranked[:TOP_FILES])
for i in range(len(LABELS)-1): prior_top.update(p for p in rank(file_cases,i)[:TOP_FILES] if counts(file_cases[p])[i])
watch_paths = rank(p for p in prior_top if counts(file_cases[p])[-1]==0 and total(file_cases[p])>0) if SETTINGS.get('exclude_latest_zero', True) else []
top_paths = [p for p in ranked if p not in watch_paths][:TOP_FILES]
syntax_paths = sorted([p for p,ids in file_cases.items() if ids & syntax_cases],key=lambda p:(-total(file_cases[p]&syntax_cases),p))[:TOP_SYNTAX]
def file_row(path, identifier, syntax_only=False):
    ids = file_cases[path] & syntax_cases if syntax_only else file_cases[path]
    single = {cid for cid in ids if len(cases[cid]['paths'])==1}
    return {'id':identifier,'path':path,'cases':sorted(ids),'counts':counts(ids),'count':total(ids),
            'single_file_count':total(single),'stack_count':total(ids-single),
            'review_messages':sorted(file_review[path]),'review_counts':review_counts(file_review[path]),
            'whole_file_cases':sorted(file_cases[path]), 'whole_file_counts':counts(file_cases[path]),
            'whole_file_count':total(file_cases[path])}
top_files = [file_row(p,f'F{i:02}') for i,p in enumerate(top_paths,1)]
watch_files = [file_row(p,f'W{i:02}') for i,p in enumerate(watch_paths,1)]
syntax_files = [file_row(p,f'S{i:02}',True) for i,p in enumerate(syntax_paths,1)]
unlocated_syntax = {cid for cid in syntax_cases if not cases[cid]['paths']}
old_rank = sorted(file_cases,key=lambda p:(-sum(counts(file_cases[p])[:-1]),p))
old_candidates = set(old_rank[:TOP_FILES])
for i in range(len(LABELS)-2):
    old_candidates.update(p for p in rank(file_cases,i)[:TOP_FILES] if counts(file_cases[p])[i])
reappeared = [file_row(p,f'RETURN{i:02}') for i,p in enumerate(sorted(p for p in old_candidates if len(LABELS)>1 and counts(file_cases[p])[-2]==0 and counts(file_cases[p])[-1]>0 and sum(counts(file_cases[p])[:-1])>0),1)]

# Rank diagnostics across all records, including those with no locator or stacks.
diagnostic_groups = defaultdict(set)
for cid, case in cases.items(): diagnostic_groups[case['group']].add(cid)
top_diagnostics = []
for i, key in enumerate(sorted(diagnostic_groups, key=lambda k:(-total(diagnostic_groups[k]), k))[:TOP_DIAGNOSTICS], 1):
    ids = diagnostic_groups[key]
    example = cases[min(ids)]
    top_diagnostics.append({'id':f'E{i:02}', 'group':key, 'title':example['message'].split('  Script location:',1)[0].strip(),
        'cases':sorted(ids), 'count':total(ids), 'counts':counts(ids),
        'paths':sorted({p for cid in ids for p in cases[cid]['paths']})})

# Whole-mod totals: one occurrence per distinct winning mod, over ALL paths.
# A multi-mod stack can contribute to multiple mods; same-mod frames never multiply.
mod_cases = defaultdict(set)
mod_paths = defaultdict(lambda:defaultdict(set))
mod_members = {}
for cid, c in cases.items():
    for path in c['paths']:
        provider = source['providers_by_run'][c['run']].get(path, {})
        fid = provider.get('winner')
        if not fid: continue
        item = source['files'][fid]
        if item['stable_id'] == 'ck3:1158310': continue
        key = file_member_key(item)
        mod_members[key] = item
        mod_cases[key].add(cid)
        mod_paths[key][c['run']].add(path)
top_mods = []
for i, key in enumerate(sorted(mod_cases, key=lambda k:(-total(mod_cases[k]), k))[:TOP_MODS], 1):
    ids = mod_cases[key]
    review_runs = {}
    for qid, q in reviews.items():
        selected_runs = []
        for index, label in enumerate(LABELS):
            if not q['counts'][index]: continue
            winners = [source['providers_by_run'][label].get(p, {}).get('winner') for p in q['paths']]
            if any(fid and file_member_key(source['files'][fid]) == key for fid in winners): selected_runs.append(label)
        if selected_runs: review_runs[qid] = selected_runs
    top_mods.append({'id':f'MOD{i:02}', 'member_key':key, 'name':mod_members[key]['mod'], 'root':mod_members[key]['mod_root'],
        'cases':sorted(ids), 'count':total(ids), 'counts':counts(ids),
        'review_messages':sorted(review_runs), 'review_runs':review_runs, 'review_counts':review_counts(review_runs, review_runs),
        'paths':sorted(set().union(*mod_paths[key].values())), 'paths_by_run':{l:sorted(mod_paths[key][l]) for l in LABELS}})

MODS = [(f'M{i:02}',m['member_key'],m.get('symbol_prefix')) for i,m in enumerate(SETTINGS['mods'],1)]
sections, mod_summaries = [], []
bom = {cid for cid,c in cases.items() if 'should be in utf8-bom encoding' in c['message'].lower()}
for code,stable_id,prefix in MODS:
    member = next(m for label in reversed(LABELS) for m in snapshots[label]['playset']['members'] if member_key(m)==stable_id)
    providers = defaultdict(lambda:{l:set() for l in LABELS})
    for label in LABELS:
        for p,provider in source['providers_by_run'][label].items():
            if not any(file_member_key(source['files'][fid])==stable_id for fid in provider['candidates']): continue
            fid=provider['winner']
            providers[file_member_key(source['files'][fid]) if fid else None][label].add(p)
    providers[stable_id]
    all_ids,all_qids,all_review_runs = set(),set(),defaultdict(set)
    for index,order in enumerate(sorted(providers,key=lambda n:(n!=stable_id,n is None,n or ''))):
        pp_by_run = providers[order]
        pp = set().union(*pp_by_run.values())
        ids = {cid for cid,c in cases.items() if set(c['paths']) & pp_by_run[c['run']]}-bom
        review_runs = {qid:[l for i,l in enumerate(LABELS) if q['counts'][i] and set(q['paths']) & pp_by_run[l]] for qid,q in reviews.items()}
        review_runs = {qid:ls for qid,ls in review_runs.items() if ls}
        qids = set(review_runs)
        winner = next((m for label in reversed(LABELS) for m in snapshots[label]['playset']['members'] if member_key(m)==order),None)
        title = member['name'] if order==stable_id else (winner['name'] if winner else 'Unresolved provider')+' — overrides of '+member['name']
        sections.append({'id':code+str(index),'mod_code':code,'title':title,'kind':'provider', 'target_mod':member,'winning_mod':winner,
                         'paths':sorted(pp),'paths_by_run':{l:sorted(v) for l,v in pp_by_run.items()},'cases':sorted(ids),'counts':counts(ids),'count':total(ids),'review_messages':sorted(qids),'review_runs':review_runs,'review_counts':review_counts(qids,review_runs)})
        all_ids.update(ids);all_qids.update(qids)
        for qid,ls in review_runs.items(): all_review_runs[qid].update(ls)
    # Explicit symbols are kept separate from source attribution.
    ids = {cid for cid,c in cases.items() if prefix and prefix.casefold() in c['message'].casefold()}-all_ids-bom
    review_runs={qid:[l for i,l in enumerate(LABELS) if q['counts'][i] and l not in all_review_runs[qid]] for qid,q in reviews.items() if prefix and prefix.casefold() in q['message'].casefold()}
    review_runs={qid:ls for qid,ls in review_runs.items() if ls};qids=set(review_runs)
    sections.append({'id':code+'REF','mod_code':code,'title':member['name']+' — additional '+(prefix or '(no prefix supplied)')+' references','kind':'symbol_reference',
                     'target_mod':member,'winning_mod':None,'paths':sorted({p for cid in ids for p in cases[cid]['paths']}),
                     'cases':sorted(ids),'counts':counts(ids),'count':total(ids),'review_messages':sorted(qids),'review_runs':review_runs,'review_counts':review_counts(qids,review_runs)})
    mod_summaries.append({'id':code,'name':member['name'],'counts':counts(all_ids),'review_counts':review_counts(all_qids,all_review_runs),
                          'additional_symbol_counts':counts(ids),'additional_symbol_review_counts':review_counts(qids,review_runs)})

for i, path in enumerate(SETTINGS.get('files', []), 1):
    ids = file_cases.get(path, set()) - bom
    qids = file_review.get(path, set())
    sections.append({'id':f'FILE{i:02}', 'title':path, 'kind':'file', 'paths':[path],
        'cases':sorted(ids), 'count':total(ids), 'counts':counts(ids), 'review_messages':sorted(qids),
        'review_runs':{qid:LABELS for qid in qids}, 'review_counts':review_counts(qids)})

CSS = '''*{box-sizing:border-box}body{margin:0;background:#f0f4f7;color:#213b4c;font:15px/1.55 system-ui}main{max-width:1600px;margin:auto;padding:24px}header,.panel,details{background:white;border:1px solid #cad9e3;border-radius:7px}header,.panel{padding:20px}nav{display:flex;flex-wrap:wrap;gap:18px;margin:20px 0}h1{font-size:29px}h2{margin-top:30px}a{color:#006b87;overflow-wrap:anywhere}code{font:12px/1.5 Consolas,monospace;display:block;overflow-wrap:anywhere}pre{font:13px/1.6 Consolas,monospace;white-space:pre-wrap;overflow-wrap:anywhere;background:#edf3f7;padding:14px}small{color:#526c7d}table{width:100%;table-layout:fixed;border-collapse:collapse;font-size:13px}th,td{padding:11px;text-align:left;vertical-align:top;border-bottom:1px solid #d8e2eb;overflow-wrap:anywhere}th{background:#e2edf4}th:first-child{width:30%}.scroll{overflow:auto}details{margin:12px 0}summary{cursor:pointer;padding:14px;font-weight:650;overflow-wrap:anywhere}.body{padding:0 16px 18px}.record{border-top:2px solid #d1e0ea;padding-top:15px;margin-top:20px}.source{padding:10px;background:#f7fafc;margin:8px 0}.meta{font-size:12px}input{width:100%;padding:10px;font:inherit}.pill{display:inline-block;background:#e5f3ec;padding:2px 8px;border-radius:4px}.flag{background:#fff4d9;padding:14px}.summary-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}.stat{font-size:24px;font-weight:650}@media(max-width:750px){main{padding:12px}table{min-width:1050px}.summary-grid{grid-template-columns:1fr}}@media print{details{break-inside:avoid}}'''
SCRIPT = '''function reveal(){const el=document.getElementById(location.hash.slice(1));if(el){for(let p=el;p;p=p.parentElement)if(p.tagName==='DETAILS')p.open=true;el.scrollIntoView()}}addEventListener('load',reveal);addEventListener('hashchange',reveal);function expandAll(){document.querySelectorAll('details').forEach(d=>{d.open=true;d.hidden=false})}function filterRecords(q){document.querySelectorAll('.searchable').forEach(d=>d.hidden=!d.textContent.toLowerCase().includes(q.toLowerCase()))}'''
CSS += '.with-source th:first-child{width:26%}.with-source th:last-child{width:32%}'
METHOD = ('Ranking counts come only from stored complete/provisional diagnostic records. Native review-shard emissions are separate and never increase a ranked occurrence count. '
          'Each diagnostic counts once per distinct full file path; repeated frames in the same file count once. Multi-file stacks contribute to each involved file, with single-file and stack counts shown separately. '
          'The resolution-review list contains files in the combined unfiltered top 20 or any earlier run\'s top 20, with zero stored occurrences in the latest selected Run; those files are excluded before selecting the final top 20. Zero is a recorded result, not a resolved assertion. '
          'Review messages are deduplicated by full message body across the selected shards, ignoring header timestamps and preserving exact body bytes including whitespace. Every emission ordinal is retained in inclusive ranges, with first/last headers, byte spans and hashes plus a digest of the full evidence list; the authenticated original shard preserves all original headers and byte positions. '
          'Each Run uses its own captured playset and source validation. Prior evidence is reused only for the identical Run ID and captured members. Source coverage limitations remain explicit; candidates are not declared winners when validation is incomplete. '
          'Source bytes/hashes are current at the validation time, and post-capture modifications are marked. Prefix references have separate sections and no inferred provider.')
METHOD = METHOD.replace('top 20', 'top '+str(TOP_FILES))
if not SETTINGS.get('exclude_latest_zero', True):
    METHOD = METHOD.replace('The resolution-review list contains files in the combined unfiltered top '+str(TOP_FILES)+" or any earlier run's top "+str(TOP_FILES)+', with zero stored occurrences in the latest selected Run; those files are excluded before selecting the final top '+str(TOP_FILES)+'. Zero is a recorded result, not a resolved assertion. ', 'Latest-zero exclusion is disabled. ')
run_table = table(['Run','Final capture','Ingestion completed','Stored diagnostic occurrences','Review emissions'],[
    [l+'<code>'+runs[l]['run_id']+'</code>',local(runs[l]['facts']['captured_at']),local(runs[l]['processed_at']),f"{runs[l]['counters']['eligible_occurrences']:,}",f"{runs[l]['counters']['review_emissions']:,}"] for l in LABELS])

def source_one(path, provider, run_labels):
    fid = provider['winner']
    if not fid: return '<div class="source"><b>Source unresolved</b><code>'+esc(path)+'</code></div>'
    f = source['files'][fid]
    def physical(item):
        return '<b>'+esc(item['mod'])+'</b> · load order '+str(item['load_order'])+'<a href="'+esc(Path(item['physical_path']).as_uri())+'"><code>'+esc(item['physical_path'])+'</code></a>'
    text = '<div class="source"><b>Winning file · '+esc(', '.join(run_labels))+'</b><br>'+physical(f)
    before = [source['files'][other] for other in provider['candidates'] if source['files'][other]['load_order']<f['load_order']]
    if 'edgy' in f['mod'].lower():
        text += '<p><b>Underlying same-path providers (nearest first)</b></p>'
        text += ''.join('<div>'+physical(item)+'</div>' for item in sorted(before,key=lambda f:-f['load_order'])) if before else '<p>No earlier same-path provider found in this captured playset.</p>'
    changed = [l for l in run_labels if f['mtime_ns']/1e9 > datetime.fromisoformat(runs[l]['facts']['captured_at']).timestamp()]
    text += '<small>SHA-256 '+f['sha256']+' · current file modified after capture: '+(', '.join(changed) or 'none')+'</small></div>'
    return text

def source_html(path, run_labels=None):
    by_state = {}
    for label in run_labels or LABELS:
        provider=source['providers_by_run'][label].get(path)
        if provider is None: continue
        signature=json.dumps([provider['candidates'].index(provider['winner']) if provider['winner'] else None,
            [{k:source['files'][fid][k] for k in ['physical_path','mod','load_order','sha256','mtime_ns']} for fid in provider['candidates']]],sort_keys=True)
        item=by_state.setdefault(signature,{'provider':provider,'labels':[]})
        item['labels'].append(label)
    return ''.join(source_one(path,item['provider'],item['labels']) for item in by_state.values()) or '<p>No retained source validation for <code>'+esc(path)+'</code></p>'

def page(title):
    note = '<p class="flag">'+esc(SETTINGS['selection_note'])+'</p>' if SETTINGS.get('selection_note') else ''
    return ['<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+esc(title)+'</title><style>'+CSS+'</style><main>',
            '<header><h1>'+esc(title)+'</h1><p>'+esc(' → '.join(runs[l]['run_id'] for l in LABELS))+'</p><p>'+esc(SETTINGS.get('evidence_mode',''))+'</p>'+note+run_table+'</header>',
            '<nav><a href="report.html">Top files and resolution review</a><a href="supplement.html">Requested-mod supplement</a><a href="review-appendix.html">Full deduplicated review shard</a><a href="#method">Counting</a><button onclick="expandAll()">Expand all</button></nav>']
def finish(body,name):
    body.append('<h2 id="method">Counting and source validation</h2><p>'+METHOD+'</p><p>Sources validated '+local(source['checked_at'])+'.</p></main><script>'+SCRIPT+'</script></html>')
    (BASE/name).write_bytes(''.join(body).encode('utf-8'))

def record_cards(ids,scope,scope_paths):
    ids = set(ids)
    vids = sorted({case_variant[cid] for cid in ids},key=lambda did:(-total(ids & set(variants[did]['cases'])),did))
    output = ''
    for did in vids:
        v = variants[did]; selected = sorted(ids & set(v['cases']))
        matching = sorted({p for cid in selected for p in cases[cid]['paths']} & set(scope_paths))
        title = f'{total(selected):,} stored occurrences · '+esc(v['source_tag'])
        content = '<p>Per-run counts: <b>'+ ' / '.join(nums(counts(selected)))+'</b></p>'
        if matching: content += '<p>Section-matching file(s):</p>'+''.join('<code>'+esc(p)+'</code>' for p in matching)
        content += '<pre class="message">'+esc(v['message'])+'</pre>'
        other_paths = sorted({r['path'] for r in v['references']}-set(scope_paths))
        if other_paths: content += '<p>Other files in this complete record / stack:</p>'+''.join(source_html(p) for p in other_paths)
        meta = '<code>'+esc(', '.join(selected))+'</code><b>Stored template body (full definition in agent JSON)</b><code>'+esc(v['template_ref'])+'</code><pre>'+esc(templates[v['template_ref']])+'</pre><b>Typed fields, presence, raw spelling and source spans</b><pre>'+esc(json.dumps(v['fields'],ensure_ascii=False,indent=2))+'</pre><b>Stored identities and emission ordinals</b><pre>'+esc(json.dumps({cid:v['provenance'][cid] for cid in selected},ensure_ascii=False,indent=2))+'</pre>'
        content += details(scope+'-'+did+'-meta','Template, keys and exact stored identities',meta)
        output += '<article id="'+scope+'-'+did+'" class="record searchable" data-cases="'+esc(' '.join(selected))+'"><h3>'+did+' · '+title+'</h3>'+content+'</article>'
    return output or '<p>No stored diagnostic records in this selection.</p>'

def review_table(qids, scope=None, run_selection=None):
    if not qids: return '<p>No review-shard messages reference these files.</p>'
    result = table(['Review message — full text in appendix','Separate repeats',*LABELS],[
        ['<a href="review-appendix.html#'+qid+'">'+qid+' · '+esc(reviews[qid]['message'].strip().splitlines()[0])+'</a>',sum(review_counts([qid],run_selection)),*nums(review_counts([qid],run_selection))]
        for qid in sorted(set(qids),key=lambda qid:(-sum(reviews[qid]['counts']),qid))])
    if scope:
        for qid in sorted(set(qids),key=lambda qid:(-sum(reviews[qid]['counts']),qid)):
            q=reviews[qid]
            content='<p>Separate review repeats Per-run counts: '+' / '.join(nums(review_counts([qid],run_selection)))+'</p><code>Engine source(s): '+esc(', '.join(q['source_tags']))+'</code><pre class="message">'+esc(q['message'])+'</pre>'
            content+=''.join(source_html(p) for p in q['paths']) or '<p>No explicit file locator; no source file is assigned.</p>'
            result+=details(scope+'-'+qid,qid+' · Complete review-shard message',content,'review-context searchable')
    return result

def ranking_table(rows):
    return table(['File','Stored total',*LABELS,'Single file / stack','Review repeats (separate)','Winning / underlying source'],[
        ['<a href="#'+r['id']+'">'+r['id']+' · '+esc(r['path'])+'</a>',f"{r['count']:,}",*nums(r['counts']),f"{r['single_file_count']:,} / {r['stack_count']:,}",' / '.join(nums(r['review_counts'])),source_html(r['path'])] for r in rows])

body = page('Diagnostics, mods and error-producing files · selected-run report')
notes = load(BASE/'agent-notes.json') if (BASE/'agent-notes.json').is_file() else {}
if any(notes.values()):
    body.append('<h2>Commentary</h2><p>Author commentary; separate from stored diagnostic evidence.</p>'+''.join(
        '<h3>'+esc(key.replace('_',' ').title())+'</h3><pre>'+esc(value)+'</pre>' for key,value in notes.items() if value))
if SETTINGS.get('excluded_runs'):
    body.append('<h2>Excluded runs</h2>'+table(['Run', 'Reason'], [[esc(r['run_id']), esc(r['reason'])] for r in SETTINGS['excluded_runs']]))
coverage_text = '; '.join(l+(': complete' if c.get('complete') else ': incomplete — '+str(c.get('issues', []))) for l,c in source['coverage_by_run'].items())
body.append('<div class="panel"><b>'+str(len(LABELS))+' stored '+('Run' if len(LABELS)==1 else 'Runs')+', in completed-ingestion order.</b><p>Rankings use stored classified occurrences. Native review emissions appear alongside the applicable files and in the complete appendix, with separate counts.</p><p>Source coverage: '+esc(coverage_text)+'</p></div>')
if TOP_DIAGNOSTICS:
    body.append(f'<h2>Top {TOP_DIAGNOSTICS} diagnostics overall</h2><p>Grouped by stored diagnostic template and non-location bindings. All recorded file/line variants appear in the expandable detail.</p>'+table(['Diagnostic','Total',*LABELS], [
        ['<a href="#'+r['id']+'">'+r['id']+' · '+esc(r['title'])+'</a>',r['count'],*nums(r['counts'])] for r in top_diagnostics]))
    for row in top_diagnostics:
        body.append(details(row['id'],row['id']+' · '+esc(row['title']), ''.join(source_html(p) for p in row['paths'])+record_cards(row['cases'],row['id'],row['paths']), 'diagnostic-section'))
if TOP_MODS:
    body.append(f'<h2>Top {TOP_MODS} error-producing mods · whole mod</h2><p>Every located stored record is considered, including files outside the top-file list. Each occurrence counts once per distinct winning mod. Multi-mod stacks contribute to each involved mod. Lower overridden providers do not receive the winner’s count.</p>'+table(['Winning mod and root','Total',*LABELS,'Located files'], [
        ['<a href="#'+r['id']+'">'+esc(r['name'])+'</a><code>'+esc(r['root'])+'</code>',r['count'],*nums(r['counts']),len(r['paths'])] for r in top_mods]))
    for row in top_mods:
        scoped = {p:{cid for cid in file_cases[p]&set(row['cases']) if p in row['paths_by_run'][cases[cid]['run']]} for p in row['paths']}
        content = table(['File','Total',*LABELS,'Winning / underlying source'],[[esc(p),total(scoped[p]),*nums(counts(scoped[p])),source_html(p,[l for l in LABELS if p in row['paths_by_run'][l]])] for p in row['paths']])
        content += '<h3>Separate native-review messages</h3>'+review_table(row['review_messages'], row['id'], row['review_runs'])
        content += record_cards(row['cases'],row['id'],[])
        body.append(details(row['id'],row['id']+' · '+esc(row['name'])+' · '+str(row['count'])+' stored occurrences',content,'mod-section'))
if reappeared:
    body.append('<div class="panel"><b>Earlier-window zero-count files with occurrences in the latest selected Run</b><p>'+ '; '.join('<code>'+esc(r['path'])+'</code>'+str(r['counts'][-1])+' stored occurrences' for r in reappeared)+'. These files no longer qualify for the latest-zero list.</p></div>')
body.append(f'<h2>Top {TOP_FILES} files by stored diagnostic occurrence count</h2>'+ranking_table(top_files))
body.append(f'<h2>High-volume files under review for possible resolution</h2><p>Earlier per-run or combined top-{TOP_FILES} membership, followed by zero stored occurrences in the latest selected Run. These are kept outside the main ranking. Review-shard repeats remain visible separately.</p>'+ranking_table(watch_files))
body.append(f'<h2>Top {TOP_SYNTAX} syntax-error-producing files</h2><p>'+str(len(syntax_files))+' qualifying files, ranked by stored syntax diagnostics only. Expand a file for its complete diagnostic inventory, including non-syntax messages.</p>'+ranking_table(syntax_files))
body.append(details('UNLOCATED','Unlocated syntax diagnostics · '+f'{total(unlocated_syntax):,}', '<p>Per-run counts: '+' / '.join(nums(counts(unlocated_syntax)))+'. No source file is assigned.</p>'+record_cards(unlocated_syntax,'UNLOCATED',[]),'file-section'))
for row in top_files+watch_files+syntax_files:
    content = source_html(row['path'])+'<h3>Review-shard evidence for this file — excluded from ranking counts</h3>'+review_table(row['review_messages'], row['id'])
    content += '<h3>Complete stored diagnostics for this file</h3><p>'+str(row['whole_file_count'])+' occurrences across all diagnostics; per-run counts: '+' / '.join(nums(row['whole_file_counts']))+'.</p>'+record_cards(row['whole_file_cases'],row['id'],[row['path']])
    body.append(details(row['id'],row['id']+' · '+esc(row['path'])+' · '+f"{row['count']:,}"+' stored occurrences',content,'file-section'))
finish(body,'report.html')

body = page('Requested mods · complete selected-run detail')
body.append('<h2>Evolution by requested mod</h2><p>Stored counts include the mod\'s files and related overriding providers, deduplicated within each mod. Overriding files retain their actual provider attribution. Review repeats are separate. UTF-8 BOM warnings are omitted from this supplement. Additional explicit symbol references are listed separately below and do not enter these attributed totals.</p>')
body.append(table(['Requested mod',*['Stored '+l for l in LABELS],*['Review '+l for l in LABELS]],[[esc(m['name']),*nums(m['counts']),*nums(m['review_counts'])] for m in mod_summaries]))
body.append(table(['Provider / reference section','Stored total',*LABELS,'Review Per-run counts'],[
    ['<a href="#'+s['id']+'">'+esc(s['title'])+'</a>',s['count'],*nums(s['counts']),' / '.join(nums(s['review_counts']))] for s in sections]))
for s in sections:
    content = '<p>Stored occurrences: '+' / '.join(nums(s['counts']))+' · separate review repeats: '+' / '.join(nums(s['review_counts']))+'</p>'
    if s['kind']=='symbol_reference': content += '<p>Exact message-prefix matches outside the source-attributed inventory. These retain their recorded locations; a prefix does not assign a winning source.</p>'
    content += table(['File','Stored total',*LABELS,'Review repeats Per-run counts','Winning and underlying sources'],[
        ['<code>'+esc(p)+'</code>',total(file_cases.get(p,set())&set(s['cases'])),*nums(counts(file_cases.get(p,set())&set(s['cases']))),' / '.join(nums(review_counts(file_review.get(p,set())&set(s['review_messages']),s['review_runs']))),source_html(p,[l for l in LABELS if p in s.get('paths_by_run',{}).get(l,[])]) if s['kind']=='provider' else source_html(p)] for p in s['paths']])
    content += '<h3>Review-shard messages — separate from stored counts</h3>'+review_table(s['review_messages'],s['id'],s['review_runs'])
    content += '<h3>Complete stored diagnostic records</h3>'+record_cards(s['cases'],s['id'],s['paths'])
    body.append(details(s['id'],esc(s['title'])+' · '+str(s['count'])+' stored occurrences',content,'scope-section'))
finish(body,'supplement.html')

body = page('Review-shard appendix · complete messages, deduplicated')
body.append('<div class="panel"><p><b>'+f'{len(reviews):,}'+' unique complete message bodies</b> across '+f'{sum(sum(q["counts"]) for q in reviews.values()):,}'+' review emissions. Each body is printed once below. Repetition counts and per-run emission identities preserve the repeats. None contributes to the main file-ranking count.</p><input aria-label="Filter review messages" placeholder="Filter complete messages, files or mod names" oninput="filterRecords(this.value)"></div>')
body.append(table(['Message','Total repeats',*LABELS,'Recorded files'],[[
    '<a href="#'+qid+'">'+qid+' · '+esc(q['message'].strip().splitlines()[0])+'</a>',sum(q['counts']),*nums(q['counts']),'<br>'.join(esc(p) for p in q['paths']) or 'No explicit file locator'] for qid,q in reviews.items()]))
for qid,q in reviews.items():
    content = '<p>Separate review repeats Per-run counts: <b>'+' / '.join(nums(q['counts']))+'</b></p><code>Engine source(s): '+esc(', '.join(q['source_tags']))+'</code><pre class="message">'+esc(q['message'])+'</pre>'
    content += ''.join(source_html(p) for p in q['paths']) or '<p>No explicit file locator; source mod and physical file are unassigned.</p>'
    content += details(qid+'-evidence','Exact emission-ordinal ranges and first/last shard evidence','<pre>'+esc(json.dumps(q['evidence'],ensure_ascii=False,indent=2))+'</pre>')
    body.append(details(qid,qid+' · '+str(sum(q['counts']))+' review repeats · '+esc(q['message'].strip().splitlines()[0]),content,'review-message searchable'))
finish(body,'review-appendix.html')

def source_export(paths):
    needed = {fid for l in LABELS for p in paths for fid in source['providers_by_run'][l].get(p,{}).get('candidates',[])}
    return {'checked_at':source['checked_at'],'checked_at_by_run':source['checked_at_by_run'],'evidence_origin_by_run':source['evidence_origin_by_run'],'provider_checked_at_by_run':{l:{p:source['provider_checked_at_by_run'][l][p] for p in sorted(paths) if p in source['provider_checked_at_by_run'][l]} for l in LABELS},'providers_by_run':{l:{p:source['providers_by_run'][l][p] for p in sorted(paths) if p in source['providers_by_run'][l]} for l in LABELS},'providers':{p:source['providers'][p] for p in sorted(paths)},
            'files':{fid:{**source['files'][fid],'modified_after_capture_by_run':{l:source['files'][fid]['mtime_ns']/1e9>datetime.fromisoformat(runs[l]['facts']['captured_at']).timestamp() for l in LABELS}} for fid in sorted(needed)}}
def export(name,inventory,ids,qids):
    ids=set(ids);qids=set(qids);vids={case_variant[cid] for cid in ids}
    paths={p for cid in ids for p in cases[cid]['paths']}|{p for qid in qids for p in reviews[qid]['paths']}
    paths.update(p for section in inventory.get('sections', []) for p in section['paths'] if p in source['providers'])
    selected_variants = {}
    for did in sorted(vids):
        v=variants[did];scoped=sorted(set(v['cases'])&ids)
        selected_variants[did]={**v,'cases':scoped,'counts':counts(scoped),'provenance':{cid:v['provenance'][cid] for cid in scoped}}
    save(name,{'schema':'ck3chronicle.run-window-stored-files.v1','runs':runs,'method':METHOD,'settings':SETTINGS,'inventory':inventory,'agent_notes':notes,
               'counts':{'stored':counts(ids),'review':review_counts(qids)},'variants':selected_variants,
               'templates':{t:templates[t] for t in sorted({v['template_ref'] for v in selected_variants.values()})},'definitions':{t:definitions[t] for t in sorted({v['template_ref'] for v in selected_variants.values()})},
               'review_messages':{qid:{k:v for k,v in reviews[qid].items() if k!='evidence'} for qid in sorted(qids)},
               'review_evidence_file':'review-evidence.json','stored_evidence_file':'stored-records.json','sources':source_export(paths)})
main_ids=set().union(*(set(r.get('whole_file_cases',r['cases'])) for r in top_files+watch_files+syntax_files+top_diagnostics+top_mods))|unlocated_syntax
main_reviews=set().union(*(set(r['review_messages']) for r in top_files+watch_files+syntax_files+top_mods))
export('report.json',{'ranking_limits':{k:SETTINGS.get(k) for k in ['top_diagnostics','top_mods','top_files','top_syntax']},'top_diagnostics':top_diagnostics,'top_mods':top_mods,'top_files':top_files,'top20_files':top_files,'resolution_review':watch_files,'earlier_zero_reappeared':reappeared,'top_syntax_files':syntax_files,'top5_syntax_files':syntax_files,'unlocated_syntax_cases':sorted(unlocated_syntax),'unlocated_syntax_counts':counts(unlocated_syntax)},main_ids,main_reviews)
supp_ids=set().union(*(set(s['cases']) for s in sections));supp_reviews=set().union(*(set(s['review_messages']) for s in sections))
export('supplement.json',{'mod_summaries':mod_summaries,'sections':sections,'bom_omitted':True},supp_ids,supp_reviews)
save('review-appendix.json',{'schema':'ck3chronicle.review-deduplicated.v1','runs':runs,'method':METHOD,'messages':reviews,
                           'full_emission_evidence_file':'review-evidence.json','shards':{l:snapshots[l]['review'] for l in LABELS},'sources':source_export({p for q in reviews.values() for p in q['paths']})})
summary={'runs':{l:runs[l]['run_id'] for l in LABELS},'top_diagnostics':top_diagnostics,'top_mods':top_mods,'stored_counts':[runs[l]['counters']['eligible_occurrences'] for l in LABELS],
         'review_counts':review_counts(reviews),'review_unique_messages':len(reviews),'top20':[{k:r[k] for k in ['path','count','counts','review_counts']} for r in top_files],
         'resolution_review':watch_files,'earlier_zero_reappeared':reappeared,'syntax':syntax_files,'unlocated_syntax_counts':counts(unlocated_syntax),'mods':mod_summaries,
         'unresolved_source_paths':[p for p,v in source['providers'].items() if v['winner'] is None]}
save('summary.json',summary)
print(json.dumps(summary,indent=2))
