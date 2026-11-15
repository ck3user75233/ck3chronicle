"""Compatibility alias for the owning packaged reporting helpers."""
from pathlib import Path
from _compat import stage
globals().update(stage(str(Path(__file__).with_name('common.py'))))
