"""Use installed runs/report CLI with the checkout's reporting consumer.

Example: python -I -B query.py --config PATH report RUN --preset syntax
"""
from pathlib import Path
import sys
import importlib.util
import ck3chronicle
reporting_root = Path(__file__).resolve().parents[2] / 'src/ck3chronicle/reporting'
spec = importlib.util.spec_from_file_location('ck3chronicle.reporting', reporting_root / '__init__.py', submodule_search_locations=[str(reporting_root)])
consumer = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = consumer
ck3chronicle.reporting = consumer
spec.loader.exec_module(consumer)

from ck3chronicle.cli import main

if __name__ == '__main__':
    sys.exit(main())
