import sys,json,re,hashlib
from pathlib import Path
from collections import defaultdict
from common import OUT
BASE=Path(__file__).resolve().parent
from common import read,client,group_key,native_key,native_references,references,render
from ck3chronicle.reporting.analysis import _record_matches
def save(name,obj):(OUT/name).write_text(json.dumps(obj,ensure_ascii=True,indent=2),encoding='utf-8')
def native_refs(body):
 out=native_references(body)
 for match in re.finditer(r'Location:\s*([^\r\n]+?)\((\d+)\):',body):
  path,line=match.group(1).strip().replace('\\','/'),int(match.group(2))
  if not any(x['path']==path and x['line']==line for x in out):out.append({'path':path,'line':line,'role':'location','trace':None,'evidence':'Explicit native Location: path(line) lexer locator'})
 return out
s=json.loads((OUT/'snapshot.json').read_text(encoding='utf-8'));run=s['run'];groups={};cases={};syntax={};syntax_unlocated=[];candidates=[]
from ck3chronicle.reporting.analysis import template_text
from ck3chronicle.reporting.syntax import syntax_query, native_syntax
query=syntax_query(triage=True)
templates={r['definition']['template_id']:template_text(r['definition']) for r in s['records']}
save('template-displays.json',templates)

def add(c,key,is_syntax):
 cid=c['id'];cases[cid]=c;c['group']=key
 g=groups.setdefault(key,{'key':key,'kind':c['kind'],'count':0,'cases':[],'representative':cid});g['count']+=c['count'];g['cases'].append(cid)
 if is_syntax:
  paths={r['path'] for r in c['references']}
  if not paths:syntax_unlocated.append(cid)
  for path in paths:
   f=syntax.setdefault(path,{'path':path,'count':0,'cases':[]});f['count']+=c['count'];f['cases'].append(cid)
for r in s['records']:
 message=render(r['definition'],r['values']);tid=r['definition']['template_id'];issyn=_record_matches(r,query)
 c={'id':f'C{r["ordinal"]}','count':r['occurrence_count'],'kind':'classified','ordinal':r['ordinal'],'identity_digest':r['identity_digest'],'template_id':tid,'message':message,'source_tag':r['provenance']['source_tag'],'match_status':r['match_status'],'references':[x for x in references(r) if x['path']]}
 add(c,'C:'+hashlib.sha256(group_key(r).encode()).hexdigest(),issyn)
 if re.search(r'unexpected|expected|syntax|parse|unterminated|escaping|trailing characters|simple assign',message,re.I):candidates.append({'id':c['id'],'count':c['count'],'message':message,'included':issyn})
raw=(OUT/'review-log.bin').read_bytes();m=json.loads((OUT/'review-manifest.json').read_bytes())
assert hashlib.sha256(raw).hexdigest()==s['review']['log_sha256']==m['log_sha256']
assert m['input_log_sha256']==run['log_sha256']
native={}
for em in m['emissions']:
 start,end=em['shard_span'];hlen=em['header_span'][1]-em['header_span'][0];body=raw[start+hlen:end].decode('utf-8',errors='surrogateescape')
 c=native.setdefault(body,{'id':f'N{em["ordinal"]}','kind':'native_review','source_family':em['source_family'],'count':0,'message':body,'message_sha256':hashlib.sha256(body.encode('utf-8',errors='surrogateescape')).hexdigest(),'emissions':[],'references':native_refs(body)})
 c['count']+=1;c['emissions'].append(em['ordinal'])
for body,c in native.items():
 issyn=native_syntax(c['source_family'],body)
 add(c,'N:'+hashlib.sha256(native_key(body).encode('utf-8',errors='surrogateescape')).hexdigest(),issyn)
 if re.search(r'unexpected|expected|syntax|parse|unterminated|escaping|backslash|invalid date|trailing characters|simple assign',body,re.I) or c['source_family'] in ['lexer.cpp','pdx_persistent_reader.cpp','pdx_gui_datatypes_reader.cpp','pdx_gui_factory.cpp','pdx_data_factory.cpp','pdx_data_statementparser.cpp']:
  candidates.append({'id':c['id'],'count':c['count'],'source_family':c['source_family'],'message':body,'included':issyn})
assert sum(r['occurrence_count'] for r in s['records'])==run['counters']['eligible_occurrences']
assert sum(c['count'] for c in native.values())==run['counters']['review_emissions']
assert len(s['records'])==run['counters']['aggregated_records']
def title(g):
 body=cases[g['representative']]['message'];label=body.split('  Error: ',1)[1].split('\n',1)[0].strip() if '  Error: ' in body else body.strip()
 return ('[Tooltip] ' if 'while building tooltip/description' in body else '')+label
ranked=sorted(groups.values(),key=lambda g:(-g['count'],g['key']))
for i,g in enumerate(ranked,1):g['representative']=max(g['cases'],key=lambda cid:(cases[cid]['count'],cid));g['rank']=i;g['title']=title(g)
top=ranked[:20];sf=sorted(syntax.values(),key=lambda x:(-x['count'],x['path']))
def locations(ids):
 result={}
 for cid in ids:
  c=cases[cid]
  for path,line in {(r['path'],r['line']) for r in c['references']}:
   l=result.setdefault((path,line),{'path':path,'line':line,'count':0,'cases':[],'traces':set(),'roles':set()});l['count']+=c['count'];l['cases'].append(cid)
   rr=[r for r in c['references'] if (r['path'],r['line'])==(path,line)];l['traces'].update(r['trace'] for r in rr if r.get('trace'));l['roles'].update(r['role'] for r in rr)
 return [{**l,'traces':sorted(l['traces']),'roles':sorted(l['roles'])} for _,l in sorted(result.items(),key=lambda x:(x[0][0],x[0][1] or 0))]
for i,g in enumerate(top,1):g['id']=f'D{i:02}';g['locations']=locations(g['cases'])
for i,g in enumerate(sf,1):g['id']=f'S{i:02}';g['locations']=[l for l in locations(g['cases']) if l['path']==g['path']]
needed={cid for g in top+sf[:5] for cid in g['cases']}|set(syntax_unlocated)
save('analysis.json',{'run':run,'top20':top,'top5_syntax':sf[:5],'syntax_file_count':len(sf),'syntax_occurrences_by_file':sum(x['count'] for x in sf),'syntax_unlocated_cases':syntax_unlocated,'group_count':len(groups),'template_displays':{cases[cid]['template_id']:templates[cases[cid]['template_id']] for cid in needed if cases[cid]['kind']=='classified'}})
save('all-cases.json',cases)
save('cases.json',{cid:cases[cid] for cid in sorted(needed)});save('syntax-candidates.json',candidates);save('all-groups.json',[{k:v for k,v in g.items() if k not in ['cases','representative','locations']} for g in ranked]);save('all-syntax-files.json',sf)
for g in top:print(g['id'],g['count'],g['title'][:220],flush=True)
print('SYNTAX',[(x['path'],x['count']) for x in sf],flush=True)
print('SYNTAX CANDIDATES',len(candidates),flush=True)
for c in candidates[:30]:print(c['id'],c['count'],'included',c['included'],c['message'][:350],flush=True)
print('SELECTED',len(needed),'locations',len({(l['path'],l['line']) for g in top+sf[:5] for l in g['locations']}),flush=True)
