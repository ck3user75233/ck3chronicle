import sys,json
from pathlib import Path
import os
OUT=Path(os.environ['CK3_REPORT_STAGE_DIR'])
from ck3chronicle import config
config.configure(os.environ['CK3_REPORT_CONFIG'])
from ck3chronicle.pipeline.request_handler import HandlerClient,COMPLETED
client=HandlerClient(Path(os.environ['CK3_REPORT_DATABASE']),access=os.environ.get('CK3_REPORT_ACCESS','reporting'))
RUN_IDS=[os.environ['CK3_REPORT_RUN_ID']]
def read(op,**args):
 r=client.result(client.submit(op,args),timeout=60)
 if r.status!=COMPLETED:raise RuntimeError(str(r))
 return r.value
def save(name,value):
 (OUT/name).parent.mkdir(parents=True,exist_ok=True)
 (OUT/name).write_text(json.dumps(value,ensure_ascii=True,indent=2),encoding='utf-8')

import re,hashlib
from ck3chronicle.pipeline.contracts import render
from ck3chronicle.reporting.source_references import source_references

def group_key(r):
 bindings=[];choices=[]
 for reg in r['values']['regions']:
  for b in reg['bindings']:
   if b['type']=='LOCATOR' or re.match(r'locations_\d+_',b['slot_id']):continue
   bindings.append([reg['name'],b['slot_id'],b['type'],b.get('present'),b.get('value'),b.get('raw_value')])
  if reg['layout'].get('literal_choices'):choices.append([reg['name'],reg['layout']['literal_choices']])
 return json.dumps([r['definition']['model_revision'],r['definition']['template_id'],bindings,choices],sort_keys=True,ensure_ascii=True)

def references(r):
 rr=source_references(r)['references'];bindings={b['slot_id']:b.get('value') for reg in r['values']['regions'] for b in reg['bindings']}
 out=[{**x,'trace':bindings.get(x['slot_id'].removesuffix('_file')+'_trace') if x.get('slot_id') else None} for x in rr]
 paths={x['path'] for x in rr}
 if len(paths)==1:
  for reg in r['values']['regions']:
   for b in reg['bindings']:
    if b['type']=='LOCATOR' and str(b.get('value','')).isdigit() and not b['slot_id'].startswith('locations_'):
     line=int(b['value']);path=next(iter(paths))
     if not any(x['path']==path and x['line']==line for x in out):out.append({'path':path,'line':line,'trace':None,'role':'parser_position','evidence':'Numeric LOCATOR assigned to the sole recorded file; original region/binding retained','region':reg['name'],'slot_id':b['slot_id']})
 return out

def native_key(body):
 # Keep exact diagnostic/context text; group script-location stacks separately.
 return body.split('  Script location: ',1)[0] if '  Script location: ' in body else body

def native_references(body):
 out=[]
 for m in re.finditer(r'file:\s*"?([^"\r\n]+?)"?\s+(?:near\s+)?line:\s*(-?\d+)(?:\s+\(([^\r\n]*)\))?',body):
  out.append({'path':m.group(1).strip().replace('\\','/'),'line':int(m.group(2)),'trace':m.group(3),'role':'location' if not out else 'supporting','evidence':'explicit native file/line text'})
 return out

_original_native_references=native_references
def native_references(body):
 out=_original_native_references(body)
 for match in re.finditer(r'Location:\s*([^\r\n]+?)\((\d+)\):',body):
  path,line=match.group(1).strip().replace('\\','/'),int(match.group(2))
  if not any(x['path']==path and x['line']==line for x in out):out.append({'path':path,'line':line,'role':'location','trace':None,'evidence':'Explicit native Location: path(line) lexer locator'})
 return out

_previous_native_references=native_references
def native_references(body):
 out=_previous_native_references(body)
 for m in re.finditer(r'\b((?:common|events|gfx|gui|localization)/[^\r\n\'"<>]*?\.(?:txt|gui|yml|dds|asset))\b',body):
  suffix=re.match(r'(?:\s+line\s*:\s*|:)(-?\d+)',body[m.end():]);line=int(suffix[1]) if suffix else None
  if not any(r['path']==m[1] and (r.get('line')==line or line is None) for r in out):
   out.append({'path':m[1],'line':line,'trace':None,'role':'explicit_native_path','evidence':'Literal game-relative path in native message'})
 return out
