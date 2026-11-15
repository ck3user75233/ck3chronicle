"""Compatibility runner for Build-SingleRunReport.ps1; shared product implementation."""
import argparse
from pathlib import Path
import sys
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--runtime',type=Path,required=True)
p.add_argument('--run',default='latest')
p.add_argument('--output',type=Path)
p.add_argument('--notes',type=Path)
p.add_argument('--render-only',action='store_true')
p.add_argument('--handler-access',choices=['control','reporting'],default='reporting')
a=p.parse_args()
sys.path.insert(0,str(a.runtime/'runtime/Lib/site-packages'))
import runpy
entry=Path(__file__).resolve().parents[1]/'reporting/run.py'
sys.argv=[str(entry),'--config',str(a.runtime/'settings/paths.toml'),'single',a.run,'--handler-access',a.handler_access]
if a.output:sys.argv += ['--output',str(a.output)]
if a.notes:sys.argv += ['--agent-notes',str(a.notes)]
if a.render_only:sys.argv += ['--render-only']
runpy.run_path(str(entry),run_name='__main__')
