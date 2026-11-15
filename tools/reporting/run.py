"""Run checkout reporting against the public handler library of this interpreter.

Invoke with the application's Python -I -B. Only reporting consumer modules come
from this checkout; the application's configuration, contracts and HandlerClient
remain installed and retain their ordinary admission checks.
"""
import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
import importlib.util
import ck3chronicle
reporting_root = Path(__file__).resolve().parents[2] / 'src/ck3chronicle/reporting'
spec = importlib.util.spec_from_file_location('ck3chronicle.reporting', reporting_root / '__init__.py', submodule_search_locations=[str(reporting_root)])
consumer = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = consumer
ck3chronicle.reporting = consumer
spec.loader.exec_module(consumer)


from ck3chronicle import config
from ck3chronicle.reporting.single_run.command import register as register_single
from ck3chronicle.reporting.window import register


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config', type=Path, required=True)
    sub = parser.add_subparsers(dest='command', required=True)
    register_single(sub.add_parser('single', help='Single-run file rankings, whole mods and complete native review'))
    register(sub.add_parser('window', help='Recent-run file report, mod addendum and native review appendix'))
    args = parser.parse_args()
    config.configure(args.config)
    return args.func(args)


if __name__ == '__main__':
    sys.exit(main())
