"""Named-mod report entry point. See tools/reporting/README.md for settings JSON.

Arguments are those of tools/reporting/run.py window, including --config before
window. The new route collects all diagnostics and native review itself.
"""
from pathlib import Path
import runpy
runpy.run_path(str(Path(__file__).resolve().parents[1]/'reporting/run.py'),run_name='__main__')
