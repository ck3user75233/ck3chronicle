import json,hashlib,shutil
from pathlib import Path
from common import OUT,read,save,client,RUN_IDS
rid=RUN_IDS[0]


run=read('get_run',run_id=rid);records=read('read_diagnostics',run_id=rid)
playset=read('read_playset',run_id=rid);review=read('read_review_metadata',run_id=rid)
paths={k:read('resolve_review_reference',reference=review[k]) for k in ['log_reference','manifest_reference']}
for key,name in [('log_reference','review-log.bin'),('manifest_reference','review-manifest.json')]:
 shutil.copyfile(paths[key],OUT/name)
save('snapshot.json',{'run':run,'records':records,'playset':playset,'review':review,'review_paths':paths})
save('handler-observation.json',client.inspect())
save('playset.json',playset)
assembly=run['facts'].get('watcher_assembly',{})
if assembly.get('concatenation') and Path(assembly['concatenation']).is_file():save('concatenation.json',json.loads(Path(assembly['concatenation']).read_text(encoding='utf-8')))
print(json.dumps({'run_id':rid,'captured_at':run['facts']['captured_at'],'ingested_at':run['processed_at'],'playset_captured':playset['playset_captured'],'members':len(playset['members']),'records':len(records),'counters':run['counters']},indent=2))
