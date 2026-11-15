import json
from pathlib import Path
from collections import defaultdict
import os
OUT=Path(os.environ['CK3_REPORT_STAGE_DIR']).parent
labels=['R1'];snapshots={};allcases={};groups={};syntax={};unlocated=[];localcases={};localanalyses={}
def load(p):return json.loads(p.read_text(encoding='utf-8'))
def save(p,x):p.write_text(json.dumps(x,ensure_ascii=True,indent=2),encoding='utf-8')
for ix,label in enumerate(labels):
 p=OUT/label;snapshots[label]=load(p/'snapshot.json');cs={k:v for k,v in load(p/'all-cases.json').items() if v['kind']=='classified'};localcases[label]=cs;a=load(p/'analysis.json');localanalyses[label]=a;titles={g['key']:g['title'] for g in load(p/'all-groups.json')}
 for cid,c in cs.items():
  nid=label+':'+cid;c={**c,'run':label,'local_id':cid,'id':nid};allcases[nid]=c
  g=groups.setdefault(c['group'],{'key':c['group'],'title':titles[c['group']],'counts':[0]*len(labels),'count':0,'cases':[]})
  g['counts'][ix]+=c['count'];g['count']+=c['count'];g['cases'].append(nid)
 for sf in load(p/'all-syntax-files.json'):
  sf={**sf,'cases':[cid for cid in sf['cases'] if cid in cs]}
  sf['count']=sum(cs[cid]['count'] for cid in sf['cases'])
  if not sf['cases']:continue
  g=syntax.setdefault(sf['path'],{'path':sf['path'],'counts':[0]*len(labels),'count':0,'cases':[]});g['counts'][ix]+=sf['count'];g['count']+=sf['count'];g['cases'] += [label+':'+cid for cid in sf['cases']]
 unlocated += [label+':'+cid for cid in a['syntax_unlocated_cases'] if cid in cs]
ranked=sorted(groups.values(),key=lambda g:(-g['count'],g['key']))
for rank,g in enumerate(ranked,1):g['rank']=rank;g['representative']=max(g['cases'],key=lambda cid:allcases[cid]['count'])
top=ranked[:20];topkeys={g['key'] for g in top}
latest=sorted(groups.values(),key=lambda g:(-g['counts'][-1],g['key']))[:20]
add=[g for g in latest if g['key'] not in topkeys]
for i,g in enumerate(top,1):g['id']=f'D{i:02}'
for i,g in enumerate(add,1):g['id']=f'A{i:02}'
rankedsyn=sorted(syntax.values(),key=lambda g:(-g['count'],g['path']));topsyn=rankedsyn[:5];topsp={g['path'] for g in topsyn}
addsyn=[g for g in sorted(syntax.values(),key=lambda g:(-g['counts'][-1],g['path']))[:5] if g['counts'][-1]>0 and g['path'] not in topsp]
for i,g in enumerate(topsyn,1):g['id']=f'S{i:02}'
for i,g in enumerate(addsyn,1):g['id']=f'AS{i:02}'
def locations(ids,pathonly=None):
 locs={}
 for cid in ids:
  c=allcases[cid];ix=labels.index(c['run'])
  for path,line in {(r['path'],r['line']) for r in c['references']}:
   if pathonly and path!=pathonly:continue
   l=locs.setdefault((path,line),{'path':path,'line':line,'counts':[0]*len(labels),'count':0,'cases':[],'traces':set(),'roles':set()})
   l['counts'][ix]+=c['count'];l['count']+=c['count'];l['cases'].append(cid)
   for ref in c['references']:
    if (ref['path'],ref['line'])==(path,line):
     if ref.get('trace'):l['traces'].add(ref['trace'])
     l['roles'].add(ref['role'])
 return [{**v,'traces':sorted(v['traces']),'roles':sorted(v['roles'])} for k,v in sorted(locs.items(),key=lambda item:(item[0][0],item[0][1] or 0))]
for g in top+add+topsyn+addsyn:g['locations']=locations(g['cases'],g.get('path'))
selected={cid for g in top+add+topsyn+addsyn for cid in g['cases']}|set(unlocated)
for label in labels:
 sel={'run':snapshots[label]['run'],'top20':[],'top5_syntax':[]}
 for target,gs in [('top20',top+add),('top5_syntax',topsyn+addsyn)]:
  for g in gs:
   ids=[cid for cid in g['cases'] if allcases[cid]['run']==label]
   if not ids:continue
   loc=locations(ids,g.get('path'));ix=labels.index(label)
   sel[target].append({'id':g['id'],'count':g['counts'][ix],'cases':[allcases[cid]['local_id'] for cid in ids],'locations':[{**l,'count':l['counts'][ix]} for l in loc],**({'path':g['path']} if 'path' in g else {})})
 save(OUT/label/'selection.json',sel)
analysis={'run_labels':labels,'runs':{k:v['run'] for k,v in snapshots.items()},'top20':top,'latest_top20':[{k:v for k,v in g.items() if k not in ('cases','locations')} for g in latest],'addendum_diagnostics':add,'top5_syntax':topsyn,'addendum_syntax':addsyn,'syntax_file_count':len(rankedsyn),'syntax_unlocated':unlocated,'excluded_run':None}
save(OUT/'analysis.json',analysis);save(OUT/'cases.json',{cid:allcases[cid] for cid in sorted(selected)})
save(OUT/'all-groups.json',[{k:v for k,v in g.items() if k not in ('cases','locations')} for g in ranked]);save(OUT/'all-syntax-files.json',rankedsyn)
print('TOP20')
for g in top:print(g['id'],g['counts'],g['title'][:170])
print('ADDENDUM',[(g['id'],g['title'],g['counts']) for g in add]);print('SYNTAX',[(g['path'],g['counts']) for g in topsyn]);print('SELECTED CASES',len(selected))
