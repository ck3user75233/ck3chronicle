"""Shared bootstrap for older explicit-runtime stage invocations."""
import os
from pathlib import Path
import runpy
import sys
ROOT=Path(__file__).resolve().parents[2]
def stage(filename):
 runtime=Path(os.environ['CK3_REPORT_RUNTIME'])
 sys.path.insert(0,str(runtime/'runtime/Lib/site-packages'))
 import importlib.util,ck3chronicle
 source=ROOT/'src/ck3chronicle/reporting'
 spec=importlib.util.spec_from_file_location('ck3chronicle.reporting',source/'__init__.py',submodule_search_locations=[str(source)])
 consumer=importlib.util.module_from_spec(spec)
 sys.modules[spec.name]=consumer
 ck3chronicle.reporting=consumer
 spec.loader.exec_module(consumer)
 from ck3chronicle import config
 cp=runtime/'settings/paths.toml'
 config.configure(cp)
 os.environ['CK3_REPORT_CONFIG']=str(cp)
 os.environ['CK3_REPORT_DATABASE']=str(config.watcher_settings().database)
 source=ROOT/'src/ck3chronicle/reporting/single_run'
 sys.path.insert(0,str(source))
 return runpy.run_path(str(source/Path(filename).name),run_name='__main__')
