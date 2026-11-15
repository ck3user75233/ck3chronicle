"""Expand top diagnostic seeds by exact recorded file, using real exported cases.

Usage: python select_files.py INPUT_REPORT OUTPUT_REPORT
No database or source mutations. Source validation is a subsequent public-handler step.
"""
import json,sys,shutil,posixpath
from pathlib import Path
from collections import defaultdict
src=Path(sys.argv[1]).resolve();out=Path(sys.argv[2]).resolve();out.mkdir(parents=True,exist_ok=True)
load=lambda p:json.loads(p.read_text(encoding='utf-8'))
save=lambda p,x:p.write_text(json.dumps(x,ensure_ascii=True,indent=2),encoding='utf-8')
a=load(src/'analysis.json');labels=a['run_labels'];seeds=a['top20'];seedkeys={g['key'] for g in seeds};cases={};titles={};spellings={}
def norm(path):return posixpath.normpath(path.replace('\\','/'))
for label in labels:
 dst=out/label;dst.mkdir(exist_ok=True)
 for name in ['snapshot.json','playset.json','all-cases.json','concatenation.json','template-displays.json','review-log.bin','review-manifest.json']:
  if (src/label/name).exists():shutil.copy2(src/label/name,dst/name)
 for g in load(src/label/'all-groups.json'):titles[g['key']]=g['title']
 for cid,c in load(src/label/'all-cases.json').items():
  if c['kind']!='classified':continue
  c={**c,'id':label+':'+cid,'local_id':cid,'run':label,'references':[dict(r) for r in c['references']]}
  for r in c['references']:
   path=norm(r['path']);canonical=spellings.setdefault(path.casefold(),path);r['path']=canonical
  c['paths']=sorted({r['path'] for r in c['references']});cases[c['id']]=c
def counts(ids):return [sum(cases[c]['count'] for c in ids if cases[c]['run']==r) for r in labels]
def total(ids):return sum(cases[c]['count'] for c in ids)
def locs(ids):
 found={}
 for cid in ids:
  c=cases[cid]
  for path,line in {(r['path'],r['line']) for r in c['references']}:
   l=found.setdefault((path,line),{'path':path,'line':line,'cases':[],'traces':set(),'roles':set()});l['cases'].append(cid)
   for r in c['references']:
    if (r['path'],r['line'])==(path,line):
     if r.get('trace'):l['traces'].add(r['trace'])
     l['roles'].add(r['role'])
 return [{**l,'count':total(l['cases']),'counts':counts(l['cases']),'traces':sorted(l['traces']),'roles':sorted(l['roles'])} for _,l in sorted(found.items(),key=lambda kv:(kv[0][0],kv[0][1] or 0))]
seedcases={cid for cid,c in cases.items() if c['group'] in seedkeys}
seedpaths={c['paths'][0] for cid,c in cases.items() if cid in seedcases and len(c['paths'])==1}
files=[]
for path in seedpaths:
 direct=sorted(cid for cid,c in cases.items() if c['paths']==[path]);related=sorted(cid for cid,c in cases.items() if len(c['paths'])>1 and path in c['paths'])
 picked=[cid for cid in direct if cid in seedcases];extra=sorted(set(direct)-set(picked))
 files.append({'path':path,'cases':direct,'counts':counts(direct),'count':total(direct),'seed_cases':picked,'seed_count':total(picked),'additional_count':total(extra),'related_stack_cases':related,'related_stack_count':total(related),'diagnostic_groups':len({cases[c]['group'] for c in direct})})
files.sort(key=lambda f:(-f['count'],f['path']))
for i,f in enumerate(files,1):f['id']=f'F{i:03}'
uncertain=defaultdict(list)
for cid in seedcases:
 c=cases[cid]
 if len(c['paths'])!=1:uncertain[(c['group'],'multiple_files' if c['paths'] else 'no_file')].append(cid)
exceptions=[]
for (key,kind),ids in uncertain.items():exceptions.append({'key':key,'title':titles[key],'kind':kind,'cases':sorted(ids),'count':total(ids),'counts':counts(ids)})
exceptions.sort(key=lambda g:(-g['count'],g['key'],g['kind']))
for i,g in enumerate(exceptions,1):g['id']=f'U{i:02}'
related=sorted({cid for f in files for cid in f['related_stack_cases']})
selected=set(seedcases)|set(related)|{cid for f in files for cid in f['cases']}|{cid for g in a['top5_syntax'] for cid in g['cases']}|set(a['syntax_unlocated'])
diagnostics=[]
for key in sorted({cases[c]['group'] for c in selected}):
 ids=sorted(cid for cid in selected if cases[cid]['group']==key);rep=max(ids,key=lambda cid:(cases[cid]['count'],cid))
 diagnostics.append({'key':key,'title':titles[key],'cases':ids,'representative':rep,'count':total(ids),'counts':counts(ids),'locations':locs(ids),'seed':key in seedkeys})
for i,g in enumerate(diagnostics,1):g['id']=f'G{i:04}'
priorities=sorted([{'id':f['id'],'kind':'file','title':f['path'],'count':f['count']} for f in files]+[{'id':g['id'],'kind':g['kind'],'title':g['title'],'count':g['count']} for g in exceptions],key=lambda x:(-x['count'],x['kind'],x['title']))
report={'schema':'ck3chronicle-file-focused-v1','source_report':str(src),'run_labels':labels,'runs':a['runs'],'seed_top20':seeds,'files':files,'uncertain_seed_entries':exceptions,'priority_top20':priorities[:20],'diagnostics':diagnostics,'related_stack_cases':related,'syntax_files':a['top5_syntax'],'syntax_unlocated':a['syntax_unlocated'],'counts':{'selected_files':len(files),'seed_occurrences':total(seedcases),'single_file_seed_occurrences':sum(f['seed_count'] for f in files),'uncertain_seed_occurrences':sum(g['count'] for g in exceptions),'expanded_single_file_occurrences':sum(f['count'] for f in files),'additional_single_file_occurrences':sum(f['additional_count'] for f in files),'related_stack_occurrences_unique':total(related),'selected_case_variants':len(selected)}}
assert report['counts']['seed_occurrences']==sum(g['count'] for g in seeds)
assert report['counts']['seed_occurrences']==report['counts']['single_file_seed_occurrences']+report['counts']['uncertain_seed_occurrences']
assert len([cid for f in files for cid in f['cases']])==len({cid for f in files for cid in f['cases']})
for f in files:
 assert set(f['cases'])=={cid for cid,c in cases.items() if c['paths']==[f['path']]}
 assert all(len(cases[c]['paths'])>1 for c in f['related_stack_cases'])
save(out/'file-analysis.json',report);save(out/'selected-cases.json',{cid:cases[cid] for cid in sorted(selected)})
for label in labels:
 selectedgroups=[]
 for g in diagnostics:
  ids=[cid for cid in g['cases'] if cases[cid]['run']==label]
  if ids:selectedgroups.append({'id':g['id'],'count':total(ids),'cases':[cases[cid]['local_id'] for cid in ids],'locations':locs(ids)})
 save(out/label/'selection.json',{'run':a['runs'][label],'top20':selectedgroups,'top5_syntax':[]})
save(out/'selection-verification.json',{'status':'passed','seed_partition_reconciled':True,'every_selected_file_fully_expanded':True,'single_file_cases_counted_once':True,'related_stacks_excluded_from_file_totals':True,'counts':report['counts']})
print(json.dumps(report['counts'],indent=2));print('UNCERTAIN',[(g['title'],g['count']) for g in exceptions])
