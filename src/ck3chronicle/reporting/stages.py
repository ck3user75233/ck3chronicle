"""Execute packaged reporting stages with this consumer and its handler library."""
import os
from pathlib import Path
import subprocess
import sys

from .. import config


def run_stage(script, output, *, work=None, run_id='', database=None, access='reporting', arguments=()):
    import ck3chronicle
    here = Path(__file__).resolve().parent
    package_root = Path(ck3chronicle.__file__).resolve().parent.parent
    env = dict(os.environ, CK3_REPORT_CONFIG=str(config.default_config_path()),
               CK3_REPORT_DATABASE=str(database or config.watcher_settings().database),
               CK3_REPORT_ACCESS=access, CK3_REPORT_RUN_ID=run_id,
               CK3_REPORT_STAGE_DIR=str(work or output))
    bootstrap = ('import sys,runpy;sys.path.insert(0,sys.argv.pop(1));'
                 'import importlib.util,ck3chronicle;from pathlib import Path;r=sys.argv.pop(1);s=importlib.util.spec_from_file_location("ck3chronicle.reporting",str(Path(r)/"__init__.py"),submodule_search_locations=[r]);m=importlib.util.module_from_spec(s);sys.modules[s.name]=m;ck3chronicle.reporting=m;s.loader.exec_module(m);'
                 'sys.path.insert(0,sys.argv.pop(1));p=sys.argv.pop(1);runpy.run_path(p,run_name="__main__")')
    script = Path(script)
    print(f'{script.name} {run_id} ...', file=sys.stderr, flush=True)
    result = subprocess.run([sys.executable, '-I', '-B', '-X', 'utf8', '-c', bootstrap,
        str(package_root), str(here), str(script.parent), str(script), *map(str, arguments)],
        env=env, capture_output=True, text=True, encoding='utf-8', errors='replace')
    logs = Path(output) / 'logs'
    logs.mkdir(exist_ok=True)
    log = logs / f'{run_id or "render"}-{script.name}.log'
    log.write_text(result.stdout + result.stderr, encoding='utf-8')
    if result.returncode:
        raise RuntimeError(f'{script.name} failed: {result.stderr[-3000:]}\nSee {log}')
