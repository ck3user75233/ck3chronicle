"""Build the TREK-9 r10.01 application wheel from checkout source and pinned G01 data."""

import argparse
from email.parser import BytesParser
import hashlib
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
G01 = "d33555a33c889a5d698fbe1955e836ca0c0539fc0fb559ee4bbee7fa1ccacc4d"
README = "ab395698ce21eda0072fea2c32a496d951e1e287f55ea186cae259c7fc851cae"
RECORD = "4130646b7af4cb627f612f049addb9028cc81a18321727faf4a20845c50e33ec"
DIST_INFO = "ck3chronicle-0.0.3.dist-info/"
DATA = "ck3chronicle-0.0.3.data/data/"
# The five CMT-683 replacements and their delivered line endings.
HOTFIX = {
    "ck3chronicle/cli.py": b"\n",
    "ck3chronicle/config.py": b"\n",
    "ck3chronicle/pipeline/reporting_transport.py": b"\n",
    "ck3chronicle/pipeline/request_handler.py": b"\r\n",
    "ck3chronicle/setup.py": b"\n",
}


def verify_digest(data, expected, name):
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError(f"SHA-256 differs for {name}")


def stage_inputs(archive, stage):
    metadata = archive.read(DIST_INFO + "METADATA")
    readme = BytesParser().parsebytes(metadata).get_payload(decode=True).replace(b"\r\n", b"\n")
    verify_digest(readme, README, "frozen package description")
    (stage / "README.md").write_bytes(readme)
    shutil.copyfile(HERE / "pyproject.toml", stage / "pyproject.toml")

    runtime = stage / "assembly-inputs/runtime"
    for name in archive.namelist():
        if name.startswith(DIST_INFO):
            continue
        payload = archive.read(name)
        if name.startswith(DATA):
            target = runtime / name.removeprefix(DATA)
        else:
            source_root = ROOT / ("tools" if name.startswith("template_learning/") else "src")
            source = (source_root / name).read_bytes().replace(b"\r\n", b"\n")
            if name in HOTFIX:
                payload = source.replace(b"\n", HOTFIX[name])
            elif source != payload.replace(b"\r\n", b"\n"):
                raise ValueError(f"Checkout source differs from G01 for {name}")
            # G01 preserves the historical, sometimes mixed, line endings.
            target = runtime / "Lib/site-packages" / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(payload)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("g01_wheel", type=Path)
    parser.add_argument("output", type=Path, help="new directory for the verified wheel")
    args = parser.parse_args()
    verify_digest(args.g01_wheel.read_bytes(), G01, args.g01_wheel)
    output = args.output.resolve()
    output.mkdir(parents=True)
    with TemporaryDirectory(dir=output) as work:
        stage = Path(work)
        with ZipFile(args.g01_wheel) as baseline:
            stage_inputs(baseline, stage)
        subprocess.run(
            [sys.executable, "-B", "-c", "from setuptools import setup; setup()",
             "bdist_wheel", "--dist-dir", "dist"],
            cwd=stage, check=True,
        )
        wheel, = (stage / "dist").glob("*.whl")
        with ZipFile(wheel) as rebuilt:
            verify_digest(rebuilt.read(DIST_INFO + "RECORD"), RECORD, "r10.01 wheel RECORD")
        wheel.rename(output / wheel.name)
    print(output / wheel.name)


if __name__ == "__main__":
    main()
