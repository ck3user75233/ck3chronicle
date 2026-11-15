"""Render a selected/validated file-focused report. Usage: python render_files.py OUTPUT_REPORT"""
import json,sys,html,re
from string import Template
from pathlib import Path
from collections import defaultdict
from datetime import datetime,timezone,timedelta
P=Path(sys.argv[1]).resolve()
ld=lambda p:json.loads(p.read_text(encoding='utf-8'))
a=ld(P/'file-analysis.json');cs=ld(P/'selected-cases.json');labels=a['run_labels'];ss={r:ld(P/r/'sources.json') for r in labels};cov={r:ld(P/r/'capture-evidence.json') for r in labels}
def e(x):return html.escape(str(x).encode('utf-8','backslashreplace').decode('utf-8').replace('\x15',r'\x15'))
def n(x):return f'{x:,}'
def local(x):return datetime.fromisoformat(x).astimezone(timezone(timedelta(hours=8))).strftime('%d %b %Y %H:%M:%S')
def table(head,rows,cls=''):
 return '<div class="scroll"><table class="'+cls+'"><thead><tr>'+''.join('<th>'+e(h)+'</th>' for h in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+str(c)+'</td>' for c in row)+'</tr>' for row in rows)+'</tbody></table></div>'
def detail(title,body,id='',cls=''):
 return '<details'+(' id="'+id+'"' if id else '')+' class="'+cls+'"><summary>'+title+'</summary><div class="body">'+body+'</div></details>'
def total(ids):return sum(cs[c]['count'] for c in ids)
defs={};gd={g['key']:g for g in a['diagnostics']};files={r+'-'+fid:{**f,'run':r,'checked_at':s['checked_at']} for r,s in ss.items() for fid,f in s['files'].items()}
for r in labels:defs.update(ld(P/r/'template-displays.json'))
from ck3chronicle.reporting.evidence import stored_export, typed_fields, review_bodies
snapshots={r:ld(P/r/'snapshot.json') for r in labels}
stored={r+':C'+str(record['ordinal']):record for r,snap in snapshots.items() for record in snap['records']}
review={r:review_bodies(snap,P/r) for r,snap in snapshots.items()}
(P/'stored-records.json').write_text(json.dumps({r:stored_export(snap['records']) for r,snap in snapshots.items()},ensure_ascii=True,separators=(',',':')),encoding='utf-8')
(P/'review-appendix.json').write_text(json.dumps(review,ensure_ascii=True,separators=(',',':')),encoding='utf-8')


def providers(path,ids):
 rows=[]
 for r in labels:
  if not any(cs[c]['run']==r for c in ids):continue
  p=ss[r]['providers'][path];fid=p['winner']
  if not fid:
   candidates='<br>'.join('<b>'+e(files[r+'-'+candidate]['mod'])+'</b><code>'+e(files[r+'-'+candidate]['physical_path'])+'</code>' for candidate in p['candidates'])
   rows.append('<p class="warning">'+e(r)+': '+e(p['note'])+'.</p>'+(detail('Observed candidates — winner unvalidated',candidates) if candidates else 'No current candidate found.'));continue
  f=files[r+'-'+fid];rows.append('<b>'+e(f['mod'])+'</b><code>'+e(f['physical_path'])+'</code><small>Load order '+str(f['load_order'])+' · '+n(f['line_count'])+' current lines · SHA-256 '+e(f['sha256'])+'</small>'+('<p class="warning">Current file modified after capture; historical bytes unverified.</p>' if f['modified_after_capture'] else ''))
 return '<br>'.join(rows)

def source_summary(ids):
 paths=sorted({ref['path'] for cid in ids for ref in cs[cid]['references']})
 if not paths:return 'No source filename recorded'
 names=set()
 for path in paths:
  for r in labels:
   provider=ss[r]['providers'].get(path,{})
   if provider.get('winner'):names.add(files[r+'-'+provider['winner']]['mod'])
 body='<br>'.join('<code>'+e(path)+'</code>'+providers(path,ids) for path in paths)
 return detail(str(len(paths))+' recorded file(s) · '+e('; '.join(sorted(names)) or 'Unresolved sources'),body)

def line_warning(path,line,ids):
 if line is None:return ''
 for r in {cs[c]['run'] for c in ids}:
  fid=ss[r]['providers'][path]['winner']
  if fid and not 1<=line<=files[r+'-'+fid]['line_count']:
   return '<p class="warning">Recorded line is outside the current provider file. Historical file contents are unverified.</p>'
 return ''
def split_groups(ids):
 groups=defaultdict(list)
 for cid in ids:groups[cs[cid]['group']].append(cid)
 return sorted(groups.items(),key=lambda kv:(-total(kv[1]),kv[0]))
def evidence(ids,full_locations=False):
 rep=max(ids,key=lambda c:(cs[c]['count'],c));c=cs[rep]
 body='<p>Representative <code>'+e(rep)+'</code> · '+e(c.get('match_status','native_review'))+'</p>'
 if c.get('template_id'):body+='<p>Template <code>'+e(c['template_id'])+'</code></p><pre>'+e(defs.get(c['template_id'],''))+'</pre>'
 body+='<pre>'+e(c['message'])+'</pre>'
 positions={}
 for cid in ids:
  c=cs[cid]
  for path,line in {(r['path'],r['line']) for r in c['references']}:
   p=positions.setdefault((path,line),{'cases':[],'traces':set()});p['cases'].append(cid);p['traces'].update(r['trace'] for r in c['references'] if (r['path'],r['line'])==(path,line) and r.get('trace'))
 if positions:
  rows=[]
  for (path,line),v in sorted(positions.items(),key=lambda kv:(kv[0][0],kv[0][1] or 0)):
   rows.append([('<code>'+e(path)+'</code>' if full_locations else '')+'Line '+e(line if line is not None else 'not recorded')+line_warning(path,line,v['cases']),n(total(v['cases'])),'<pre>'+e('\n'.join(sorted(v['traces'])))+'</pre><code>'+e(', '.join(v['cases']))+'</code>']+([providers(path,v['cases'])] if full_locations else []))
  body+=table(['Recorded location','Occurrences','Trace / exact case identities']+(['Current provider'] if full_locations else []),rows,'locations')
 else:body+='<p>No recorded source file. Cases: <code>'+e(', '.join(ids))+'</code></p>'
 for cid in ids:
  if cid in stored:
   record=stored[cid]
   exact='<pre>'+e(cs[cid]['message'])+'</pre><pre>'+e(json.dumps(typed_fields(record),ensure_ascii=False,indent=2))+'</pre><pre>'+e(json.dumps(record['provenance'],ensure_ascii=False,indent=2))+'</pre>'
   body+=detail('Complete stored variant '+e(cid)+' — typed values, raw spelling and source spans',exact)
 return body
def group_rows(ids):
 rows=[]
 for key,part in split_groups(ids):
  message=cs[max(part,key=lambda cid:(cs[cid]['count'],cid))]['message']
  title=message.split('  Error: ',1)[1].split('\n',1)[0].strip() if '  Error: ' in message else message.strip()
  if 'while building tooltip/description' in message:title='[Tooltip] '+title
  rows.append([gd[key]['id'],e(title),n(total(part)),('Top-20 seed' if gd[key]['seed'] else 'Additional diagnostic'),detail('Message, template and locations',evidence(part))])
 return rows
notes=[
 'Selection starts with the 20 highest-frequency diagnostic groups in the requested Run selection. At exact stored case-variant level, one distinct recorded file makes a file seed. Several lines/frames in that same file still qualify. Multiple distinct files or no file remain uncertain diagnostic entries.',
 'For each selected file, include every other stored classified case whose recorded locations name that one file. Group by full game-relative path, never basename alone. Separators and redundant dot components are normalized; Windows case variants share the first recorded spelling. Identity/template and non-location bindings remain intact.',
 'All multi-file cases referencing any selected file are also included as related stack evidence. They are excluded from single-file totals and listed once globally, with links from each relevant file. Related counts in different file sections can overlap and must not be summed.',
 'The appendix ranks the highest 20 consolidated file/uncertain entries by their expanded occurrence counts. Every file selected from the original 20 groups remains available in the full index and detail sections. This is not an independently computed global top 20 files, and selection can yield more than 20 files.',
 'A seed diagnostic group can be split between files and uncertain variants. Its original whole-group count is shown in the main report and selection audit; it is never assigned wholesale to each referenced file. Single-file cases appear in one file total only. No-file seed variants retain their own subset count.',
 'One recorded file establishes association, not proof of fault. Stack order is not used to select a culprit. Missing paths remain unassigned. Current source winners follow each captured playset order; physical paths, candidate providers, hashes and line bounds are preserved. Current bytes are not historical snapshots.',
 'Counts are diagnostic occurrences, not a reconstruction of error-log emission headers. Rankings count classified records only. Native review emissions appear separately in the complete review appendix. Encoding warnings and semantic errors remain labelled; syntax rankings use the established explicit structural/token/escaping definition.',
 'Recorded line mentions can overlap inside an occurrence. Do not sum line counts to reconstruct a file total. Full source validation and raw stored identities remain available to agents. This work reads logs and source metadata; it makes no script-review or patch-causality claim.'
]
css='''*{box-sizing:border-box}body{margin:0;background:#f2f5f8;color:#20374a;font:15px/1.5 system-ui}main{max-width:1550px;padding:28px;margin:auto}header,.panel,details{background:white;border:1px solid #d5e0e9;border-radius:8px}header,.panel{padding:20px}h1{font-size:32px}h2{margin-top:30px}a{color:#006b87;overflow-wrap:anywhere}nav{display:flex;flex-wrap:wrap;gap:18px;margin:20px 0}.scroll{overflow:auto}table{width:100%;border-collapse:collapse;table-layout:fixed;font-size:13px}th,td{text-align:left;padding:10px;vertical-align:top;border-bottom:1px solid #d6e1e9;overflow-wrap:anywhere}th{background:#e5eef4}.priority th:nth-child(1){width:5%}.priority th:nth-child(2){width:38%}.priority th:nth-child(3){width:10%}.priority th:nth-child(4){width:12%}.priority th:nth-child(5){width:35%}.groups th:nth-child(1){width:7%}.groups th:nth-child(2){width:35%}.groups th:nth-child(3){width:9%}.groups th:nth-child(4){width:13%}.groups th:nth-child(5){width:36%}code{display:block;font:12px/1.5 Consolas,monospace;overflow-wrap:anywhere}pre{font:12px/1.5 Consolas,monospace;white-space:pre-wrap;overflow-wrap:anywhere;max-height:340px;overflow:auto;background:#edf3f7;padding:10px}small{color:#526b7e;overflow-wrap:anywhere}.warning{padding:12px;background:#fff3d9;border-left:4px solid #b7811b}summary{cursor:pointer;font-weight:650;padding:13px;overflow-wrap:anywhere}details{margin:10px 0}.body{padding:0 15px 15px}td summary{font-size:12px;padding:4px}.search{width:100%;padding:10px;font:inherit;margin:10px 0;border:1px solid #aabfcc}@media(max-width:760px){main{padding:12px}table{min-width:1000px}h1{font-size:25px}}'''
title=' · '.join(r['run_id'].split('-')[-1] for r in a['runs'].values());c=a['counts'];filemap={f['id']:f for f in a['files']};umap={g['id']:g for g in a['uncertain_seed_entries']}
css+='.main-ranking th:nth-child(1){width:6%}.main-ranking th:nth-child(2){width:42%}.main-ranking th:nth-child(3){width:10%}.main-ranking th:nth-child(4){width:42%}'
agent_notes=ld(P/'agent-notes.json')
allowed={'author','summary','findings','follow_up','caveats'}
if not isinstance(agent_notes,dict) or set(agent_notes)-allowed or any(not isinstance(v,str) for v in agent_notes.values()):
 raise ValueError('Agent notes must contain only author, summary, findings, follow_up and caveats, with string values.')
notes_html='<section id="agent-notes"><h2>Agent commentary</h2><p>Optional agent-written interpretation; separate from calculated evidence.</p>'
for key,label in [('author','Author'),('summary','Summary'),('findings','Findings'),('follow_up','Follow-up'),('caveats','Caveats')]:
 notes_html+='<div class="panel"><b>'+label+'</b><p style="white-space:pre-wrap">'+(e(agent_notes.get(key,'')) if agent_notes.get(key,'').strip() else '<i>Reserved for agent input.</i>')+'</p></div>'
notes_html+='</section>'
coverage_html='<h2 id="coverage">Run evidence</h2>'+table(['Run','Capture / ingestion (HKT)','Error emissions','Retained error timestamps','Snapshots / stored playset'],[[e(run['run_id']),local(run['facts']['captured_at'])+'<br>'+local(run['processed_at']),n(run['counters']['recognized_emissions']),e((cov[r].get('first_error_header') or 'Unavailable')[:10]+' – '+(cov[r].get('last_error_header') or 'Unavailable')[:10]),str(cov[r].get('snapshot_count') or 'Unavailable')+' / '+str(len(ld(P/r/'playset.json')['members']))+' members'] for r,run in a['runs'].items()])
for r,coverage in cov.items():
 additions=coverage.get('error_append_bytes',[])
 last=next((i for i in range(len(additions),0,-1) if additions[i-1]),None)
 if last and last<len(additions):coverage_html+='<p class="warning">Error bytes last increased at snapshot '+str(last)+' of '+str(len(additions))+'. Later snapshots add none. Counts describe retained evidence; they do not establish an error-free remainder of the session.</p>'
 for missing in coverage.get('unavailable',[]):coverage_html+='<p class="warning">'+e(missing)+'</p>'
unresolved_paths=sorted({path for source in ss.values() for path,v in source['providers'].items() if v['winner'] is None})
changed_line_paths=sorted({l['path'] for r in labels for g in ld(P/r/'selection.json')['top20'] for l in g['locations'] if l.get('line_in_current_file') is False})
if unresolved_paths:coverage_html+='<p class="warning">Current winning provider unresolved for '+str(len(unresolved_paths))+' path(s). See source evidence within each diagnostic; observed candidates are not validated winners.</p>'
for r,sources in ss.items():
 if not sources['coverage']['complete']:
  coverage_html+=detail('Source validation incomplete',table(['Path','Reason'],[[e(issue.get('path') or 'Unavailable'),e(issue.get('reason','Unavailable'))] for issue in sources['coverage'].get('issues',[])]))
if changed_line_paths:coverage_html+='<p class="warning">Some recorded lines are outside the current provider file in: '+e('; '.join(changed_line_paths))+'. Locations are preserved as logged; current file contents cannot validate those historical lines.</p>'
main_html='<h2 id="main-top20">Top 20 diagnostics by occurrence count</h2><p>Ranked across this run only. Every recorded location is retained in the diagnostic details. A source association does not establish which script caused a call-stack error.</p>'
main_html+=table(['ID','Diagnostic','Occurrences','Recorded files / current providers'],[[g['id'],'<a href="#main-'+g['id']+'">'+e(g['title'])+'</a>',n(g['count']),source_summary(g['cases'])] for g in a['seed_top20']],'main-ranking')
main_html+='<h2 id="main-syntax">Top five files by syntax-error count</h2>'
if not a['syntax_files']:main_html+='<p>No explicit syntax errors identified in this retained log; no files qualify.</p>'
else:
 for f in a['syntax_files']:assert total(f['cases'])==f['count']
 main_html+=table(['File','Syntax occurrences','Current provider','Exact diagnostics'],[[e(f['path']),n(f['count']),providers(f['path'],f['cases']),detail('Messages and all locations',''.join(evidence(ids,True) for key,ids in split_groups(f['cases'])))] for f in a['syntax_files']])
if a.get('syntax_unlocated'):main_html+='<p>Syntax occurrences without a file: '+n(total(a['syntax_unlocated']))+'</p>'+evidence(a['syntax_unlocated'],True)
main_html+='<h2 id="main-details">Top-20 diagnostic details</h2><p>Location counts may overlap within a single occurrence and must not be summed. Current provider hashes and paths describe validation time, not historical file bytes.</p>'
for g in a['seed_top20']:
 assert total(g['cases'])==g['count']
 main_html+=detail(g['id']+' · '+n(g['count'])+' · '+e(g['title']),evidence(g['cases'],True),'main-'+g['id'])
p=['<h2 id="consolidation">Appendix: file consolidation</h2><nav><a href="#priorities">Consolidated priorities</a><a href="#file-index">All files</a><a href="#uncertain">Uncertain attribution</a><a href="#stacks">Related stacks</a><a href="#audit">Selection audit</a></nav>']
p.append('<div class="panel"><p><b>'+n(c['selected_files'])+' selected files; '+n(c['additional_single_file_occurrences'])+' additional single-file occurrences surfaced.</b> Broad diagnostic groups can select many files; all are retained below. File counts combine all diagnostic types naming that one file.</p><p>The original seed total partitions exactly: '+n(c['single_file_seed_occurrences'])+' single-file occurrences + '+n(c['uncertain_seed_occurrences'])+' uncertain occurrences = '+n(c['seed_occurrences'])+'. Expanded file totals are '+n(c['expanded_single_file_occurrences'])+'. A further '+n(c['related_stack_occurrences_unique'])+' distinct related multi-file occurrences are shown separately and excluded from those file totals.</p></div>')
p.append('<h2 id="priorities">Top 20 follow-up entries after file consolidation</h2><p>Files and uncertain diagnostic entries are ranked together. Full-path file buckets contain every single-file diagnostic found for that selected file.</p>')
rows=[]
for x in a['priority_top20']:
 if x['kind']=='file':
  f=filemap[x['id']];extra=str(f['diagnostic_groups'])+' diagnostic groups<br>'+n(f['additional_count'])+' added occurrences';source=providers(f['path'],f['cases'])
 else:extra='Uncertain attribution';source='Multiple recorded files; no culprit selected.' if x['kind']=='multiple_files' else 'No usable source filename.'
 rows.append([x['id'],'<a href="#'+x['id']+'">'+e(x['title'])+'</a>',n(x['count']),extra,source])
p.append(table(['ID','File / uncertain diagnostic','Occurrences','Scope','Current source / attribution'],rows,'priority'))
p.append('<h2 id="file-index">All '+str(len(a['files']))+' selected files</h2><p>Search by filename or open a file to see its complete diagnostic inventory. Source identity uses the full relative path.</p><input class="search" aria-label="Filter files" placeholder="Filter file paths" oninput="filterFiles(this)">')
p.append(detail('Complete file index',table(['File','Single-file total','Seed total','Additional','Diagnostic groups','Related stack count'],[['<a href="#'+f['id']+'">'+e(f['path'])+'</a>',n(f['count']),n(f['seed_count']),n(f['additional_count']),f['diagnostic_groups'],n(f['related_stack_count'])] for f in a['files']],'file-index-table')))
for f in a['files']:
 body='<p><b>'+n(f['count'])+' single-file occurrences</b> = '+n(f['seed_count'])+' from top-20 seeds + '+n(f['additional_count'])+' additional. '+str(f['diagnostic_groups'])+' distinct diagnostic groups.</p>'+providers(f['path'],f['cases'])
 body+=table(['ID','Diagnostic','Count','Selection','Exact evidence'],group_rows(f['cases']),'groups')
 if f['related_stack_cases']:body+='<p class="warning">'+n(f['related_stack_count'])+' related multi-file occurrences also name this file. They are excluded above. <a href="#stacks">View unassigned stacks</a>. Case identities: <code>'+e(', '.join(f['related_stack_cases']))+'</code></p>'
 p.append(detail(f['id']+' · '+n(f['count'])+' · '+e(f['path']),body,f['id'],'file-bucket'))
p.append('<h2 id="uncertain">Seed diagnostics with uncertain file attribution</h2><p>These variants remain reportable on their own frequency. Their counts are only the uncertain subset of each original group.</p>')
for u in a['uncertain_seed_entries']:p.append(detail(u['id']+' · '+n(u['count'])+' · '+e(u['title']),'<p>'+e(u['kind'])+'; no file designated as the cause.</p>'+evidence(u['cases'],True),u['id'],'uncertain'))
p.append('<h2 id="stacks">Related multi-file stacks</h2><p>'+n(c['related_stack_occurrences_unique'])+' occurrences, deduplicated across selected files. They are associated evidence, excluded from single-file totals.</p>')
for i,(key,ids) in enumerate(split_groups(a['related_stack_cases']),1):p.append(detail('T'+str(i).zfill(3)+' · '+n(total(ids))+' · '+e(gd[key]['title']),evidence(ids,True),'T'+str(i).zfill(3),'related-stack'))
p.append('<h2 id="audit">Original top-20 selection audit</h2>')
audit=[]
for g in a['seed_top20']:
 ids=[cid for cid,c in cs.items() if c['group']==g['key']];base=[cid for cid in ids if cid in g['cases']];single=[cid for cid in base if len(cs[cid]['paths'])==1];multi=[cid for cid in base if len(cs[cid]['paths'])>1];none=[cid for cid in base if not cs[cid]['paths']]
 assert total(base)==g['count']==total(single)+total(multi)+total(none)
 audit.append([g['id'],e(g['title']),n(g['count']),n(total(single)),n(total(multi)),n(total(none))])
p.append(table(['Original ID','Original diagnostic','Seed total','Single-file variants','Multi-file variants','No-file variants'],audit,'audit'))
p.append('<h2 id="method">Method and evidence limits</h2><ol>'+''.join('<li>'+e(note)+'</li>' for note in notes)+'</ol><p><small>Generated '+local(datetime.now(timezone.utc).isoformat())+' HKT</small></p>')
script='function openHash(){const n=document.getElementById(location.hash.slice(1));if(n){for(let p=n;p;p=p.parentElement)if(p.tagName==="DETAILS"){p.open=true;p.hidden=false}n.scrollIntoView()}}addEventListener("hashchange",openHash);addEventListener("load",openHash);function filterFiles(input){for(const d of document.querySelectorAll("details.file-bucket"))d.hidden=!d.querySelector("summary").textContent.toLowerCase().includes(input.value.toLowerCase())}'
main_html+='<h2 id="native-review">Complete native review evidence</h2><p>Separate emission counts; excluded from classified rankings. Every exact body is shown with its repeats and original source spans. <a href="review-appendix.json">Native evidence JSON</a> · <a href="stored-records.json">All stored definitions and values</a></p>'
for label,bodies in review.items():
 main_html+='<p>'+e(label)+': '+n(sum(b['count'] for b in bodies))+' emissions / '+n(len(bodies))+' exact bodies.</p>'
 for i,b in enumerate(bodies,1):
  main_html+=detail(e(label)+' native '+str(i)+' · '+n(b['count'])+' emissions','<pre>'+e(b['message'])+'</pre>'+detail('Every native emission and span','<pre>'+e(json.dumps(b['emissions'],ensure_ascii=False,indent=2))+'</pre>'))
template=Template((Path(__file__).parent/'templates/single-run.html').read_text(encoding='utf-8'))
(P/'report.html').write_bytes(template.substitute(title=e(title),style=css,coverage=coverage_html,agent_notes=notes_html,main_report=main_html,consolidation=''.join(p),script=script).encode('utf-8'))
# Compact machine export: diagnostics, cases, source registry and stacks are shared.
refs=[];refidx={};stacks=[];stackidx={};case_rows={}
for cid,c in cs.items():
 stack=[]
 for ref in c['references']:
  row=[ref['path'],ref['line'],ref.get('trace'),ref['role']];k=json.dumps(row)
  if k not in refidx:refidx[k]=len(refs);refs.append(row)
  stack.append(refidx[k])
 sk=json.dumps(stack)
 if sk not in stackidx:stackidx[sk]=len(stacks);stacks.append(stack)
 case_rows[cid]=[c['count'],gd[c['group']]['id'],c.get('identity_digest') or c.get('message_sha256'),c.get('match_status','native_review'),stackidx[sk],c.get('emissions')]
definitions={}
for g in a['diagnostics']:
 rep=cs[g['representative']];definitions[g['id']]={'key':g['key'],'title':g['title'],'seed':g['seed'],'template_id':rep.get('template_id'),'representative_case':rep['id'],'message':rep['message']}
used_templates={v['template_id']:defs[v['template_id']] for v in definitions.values() if v.get('template_id')}
agent={'schema':'ck3chronicle.single-run-report.v1','agent_notes':agent_notes,'runs':a['runs'],'method':notes,'counts':a['counts'],'priority_top20':a['priority_top20'],'files':a['files'],'uncertain_seed_entries':a['uncertain_seed_entries'],'related_stack_cases':a['related_stack_cases'],'diagnostics':definitions,'templates':used_templates,'cases':case_rows,'references':refs,'stacks':stacks,'sources':files,'providers':{r:s['providers'] for r,s in ss.items()},'coverage':cov,'syntax_files':a['syntax_files'],'columns':{'case':['count','diagnostic_id','stored_identity_or_native_sha256','status','stack_index','native_emission_ordinals_or_null'],'reference':['relative_path','line_or_null','trace_or_null','role']},'seed_top20':[{'id':g['id'],'diagnostic_id':gd[g['key']]['id'],'key':g['key'],'count':g['count'],'cases':g['cases']} for g in a['seed_top20']]}
agent['stored_evidence_file']='stored-records.json'
agent['native_review_file']='review-appendix.json'
agent['accounting']={r:{'classified_occurrences':snap['run']['counters']['eligible_occurrences'],'native_review_emissions':snap['run']['counters']['review_emissions']} for r,snap in snapshots.items()}
agent['source_validation']={r:{'checked_at':s['checked_at'],'complete':s['coverage']['complete'],'issues':s['coverage'].get('issues',[])} for r,s in ss.items()}
(P/'agent-report.json').write_text(json.dumps(agent,ensure_ascii=True,separators=(',',':')),encoding='utf-8')
unresolved=[{'run':r,'path':path} for r,s in ss.items() for path,v in s['providers'].items() if v['winner'] is None]
out_of_bounds=[{'run':r,'path':l['path'],'line':l['line']} for r in labels for g in ld(P/r/'selection.json')['top20'] for l in g['locations'] if l.get('line_in_current_file') is False]
result={'status':'passed','files':len(a['files']),'uncertain_entries':len(a['uncertain_seed_entries']),'priorities':len(a['priority_top20']),'selected_case_variants':len(cs),'all_seed_counts_reconciled':True,'unresolved_sources':unresolved,'current_line_bounds_failures':out_of_bounds,'agent_bytes':(P/'agent-report.json').stat().st_size,'html_bytes':(P/'report.html').stat().st_size}
result['source_validation_complete']=all(s['coverage']['complete'] for s in ss.values())
(P/'verification.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print(json.dumps(result,indent=2))
