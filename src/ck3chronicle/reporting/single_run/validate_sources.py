import json,hashlib,re
from pathlib import Path
from datetime import datetime,timezone
from collections import defaultdict
from common import OUT,client,save
from ck3chronicle import config
from ck3chronicle.reporting.source_search import SourceSearch
a=json.loads((OUT/'selection.json').read_text(encoding='utf-8'));s=json.loads((OUT/'snapshot.json').read_text(encoding='utf-8'));run=a['run']
paths=sorted({l['path'] for g in a['top20']+a['top5_syntax'] for l in g['locations']})
search=SourceSearch(client,excerpts=False,scratch_directory=str(OUT))
if not paths:result={'files':[],'coverage':{'complete':True,'issues':[]}}
elif not s['playset'].get('playset_captured'):
 result={'files':[],'coverage':{'complete':False,'issues':[{'path':None,'reason':'Captured playset unavailable; winning providers cannot be validated.'}]}}
else:result=search.search({'files':paths},run_id=run['run_id'])
entries=list(result['files']);descriptor_notes={}
local_mods=config.ROOT_LOCAL_MODS
for path in paths:
 if path.startswith('mod/'):
  desc=local_mods/Path(path).name
  if desc.is_file():
   workshop_id=desc.stem.removeprefix('ugc_')
   members=[m for m in s['playset']['members'] if Path(m['path']).name==workshop_id]
   name=re.search(r'^name\s*=\s*"([^"]+)"',desc.read_text(encoding='utf-8-sig',errors='replace'),re.M)
   m=members[0] if len(members)==1 else {'name':name.group(1) if name else desc.name,'path':str(local_mods),'load_order':-1,'stable_id':None}
   entries.append({'relative_path':path,'physical_path':str(desc),'member':m})
   descriptor_notes[path]='Direct logged launcher descriptor; not virtual content override resolution. '+('Associated captured member.' if members else 'No associated captured member established.')
files={};by_path={}
for c in sorted(entries,key=lambda c:(c['relative_path'],c['member']['load_order'],c['physical_path'])):
 p=Path(c['physical_path']);before=p.stat();raw=p.read_bytes();after=p.stat()
 assert (before.st_size,before.st_mtime_ns)==(after.st_size,after.st_mtime_ns)
 fid=f'F{len(files)+1:03}';m=c['member']
 files[fid]={'path':c['relative_path'],'physical_path':str(p.resolve()),'mod':m['name'],'mod_root':m['path'],'load_order':m['load_order'],'stable_id':m.get('stable_id'),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),'line_count':len(raw.decode('utf-8-sig',errors='replace').splitlines()),'mtime_ns':after.st_mtime_ns,'modified_after_capture':after.st_mtime_ns/1e9>datetime.fromisoformat(run['facts']['captured_at']).timestamp()}
 by_path.setdefault(c['relative_path'],[]).append(fid)
providers={}
for path in paths:
 choices=by_path.get(path,[]);last=max([files[x]['load_order'] for x in choices],default=None);win=[x for x in choices if files[x]['load_order']==last]
 complete=result['coverage']['complete'] or path in descriptor_notes
 providers[path]={'winner':win[0] if len(win)==1 and complete else None,'candidates':choices,'note':descriptor_notes.get(path,'Source inventory incomplete; candidates are not validated winners' if not complete else ('Current unique last-load-order provider' if len(win)==1 else 'No unique current provider resolved'))}
for g in a['top20']+a['top5_syntax']:
 for l in g['locations']:
  fid=providers[l['path']]['winner'];l['line_in_current_file']=1<=l['line']<=files[fid]['line_count'] if fid and l['line'] is not None else None
save('selection.json',a)
save('sources.json',{'checked_at':datetime.now(timezone.utc).isoformat(),'method':'Current existing files under this Run only, with captured order, byte hashes and line bounds. No script review or historical-byte claim.','playset_provenance':'playset.json','coverage':result['coverage'],'files':files,'providers':providers})
assembly=run['facts'].get('watcher_assembly',{})
coverage={'run_id':run['run_id'],'error_sha256':run['log_sha256'],'snapshot_count':assembly.get('snapshot_count'),'first_error_header':None,'last_error_header':None,'error_append_bytes':[], 'unavailable':[]}
protected=config.ROOT_CK3CHRONICLE/'pending'/run['facts']['capture_id']
if (protected/'error.log').is_file():
 raw=(protected/'error.log').read_bytes();assert hashlib.sha256(raw).hexdigest()==run['log_sha256']
 headers=[x.decode('utf-8',errors='replace') for x in raw.splitlines() if re.match(rb'^\[\d\d:\d\d:\d\d\]\[[^]]+\]\[[^]]+\]:',x)]
 coverage.update(protected_capture=str(protected),error_header_count=len(headers),first_error_header=headers[0] if headers else None,last_error_header=headers[-1] if headers else None)
else:coverage['unavailable'].append('Protected error.log is unavailable; header time range cannot be checked.')
first=Path(assembly['playset_source']) if assembly.get('playset_source') else None
if first and first.is_file():
 firstplayset=json.loads(first.read_text(encoding='utf-8'))
 coverage['first_snapshot_members_match_stored']=firstplayset['members']==s['playset']['members']
 if (first.parent/'debug.log').is_file():
  with (first.parent/'debug.log').open('r',encoding='utf-8',errors='replace') as f:
   coverage['first_snapshot_debug_first_line']=f.readline().rstrip();coverage['first_snapshot_mounts']=sum('Mounted Data: ' in x and 'virtualfilesystem_physfs.cpp' in x for x in f)
else:coverage['unavailable'].append('Startup snapshot is unavailable; using the stored playset.')
if (OUT/'concatenation.json').is_file():
 concatenation=json.loads((OUT/'concatenation.json').read_text(encoding='utf-8'))
 coverage['error_append_bytes']=[x['bytes_appended'] for x in concatenation['files']['error.log']]
save('capture-evidence.json',coverage)
cs=json.loads((OUT/'all-cases.json').read_text(encoding='utf-8'))
for g in a['top20'][:7]:
 counts=defaultdict(int)
 for cid in g['cases']:
  c=cs[cid]
  for path in {r['path'] for r in c['references']}:counts[path]+=c['count']
 print(g['id'],[(p,n,files[providers[p]['winner']]['mod'] if providers[p]['winner'] else None) for p,n in sorted(counts.items(),key=lambda kv:-kv[1])[:4]])
print('SYNTAX',[(f['path'],f['count'],files[providers[f['path']]['winner']]['mod'] if providers[f['path']]['winner'] else None) for f in a['top5_syntax']])
print('UNRESOLVED',[p for p,x in providers.items() if x['winner'] is None]);print('OUT OF RANGE',[(l['path'],l['line']) for g in a['top20']+a['top5_syntax'] for l in g['locations'] if l['line_in_current_file'] is False])
