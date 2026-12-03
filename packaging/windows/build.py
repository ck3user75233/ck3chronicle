"""Offline outer bundle builder. Consumes pinned inputs; never builds the wheel."""
from __future__ import annotations

import argparse
import base64
import csv
from email.parser import BytesHeaderParser
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import re
import shutil
import zipfile

HERE = Path(__file__).resolve().parent
# Optional CPython editor, demonstrations and native interpreter test fixtures.
# These are not CK3Chronicle user features; retain ordinary stdlib dependencies.
RUNTIME_EXCLUDED_TREES = ("Lib/idlelib/", "Lib/turtledemo/")
RUNTIME_EXCLUDED_FILES = frozenset(
    "DLLs/" + name + ".pyd" for name in (
        "_ctypes_test", "_testbuffer", "_testcapi", "_testclinic", "_testconsole",
        "_testimportmultiple", "_testinternalcapi", "_testmultiphase", "_testsinglephase",
    )
) | {"Lib/email/architecture.rst"}

# Reviewed outer documentation. Wheel metadata and dependency licenses remain
# with their authenticated inputs. Add new public guides here when shipping them.
PUBLIC_DOCUMENTS = {
    "INSTALL.md", "RELEASE_NOTES.md", "START-HERE.txt", "THIRD_PARTY_NOTICES.md",
    "notices/ripgrep-LICENSE-MIT.txt",
    *("docs/user/" + name + ".md" for name in (
        "AGENT_REPORTING", "CLI_REFERENCE", "CONFIGURATION_REFERENCE",
        "DISTRIBUTION_REFERENCE", "EXTERNAL_DATA", "INSTALLATION", "INTRODUCTION",
        "ORIENTATION", "PIPELINE_REFERENCE", "PLANNED_FEATURES", "PRODUCT_VERSION",
        "README", "RELEASE_REFERENCE", "REPORT_QUERY_REFERENCE", "STORED_REPORTING",
        "TROUBLESHOOTING", "WINDOWS_STARTUP", "WORKFLOWS",
    )),
    "docs/user/images/setup-folders-c9-crop.png",
    *("docs/user/templates/" + name + ".json" for name in (
        "holy-roman-triumph", "mod-addendum", "param-null", "ranked-single",
        "ranked-window", "recent-five", "syntax",
    )),
}


def check_public_archive(archive):
    """Inspect the actual member names and decompressed bytes, including nested ZIPs."""
    encodings = ("utf-8", "utf-16-le", "utf-16-be")
    patterns = [re.compile(re.escape("nateb".encode(enc)), re.I) for enc in encodings]
    checked = 0
    for member in archive.infolist():
        data = archive.read(member)
        if "nateb" in member.filename.casefold() or any(p.search(data) for p in patterns):
            raise ValueError(f"Private account name in archive member: {member.filename}")
        checked += 1
        if data.startswith(b"PK\x03\x04") and zipfile.is_zipfile(io.BytesIO(data)):
            with zipfile.ZipFile(io.BytesIO(data)) as nested:
                checked += check_public_archive(nested)
    return checked
ENTRY_POINTS = {
    "Setup.cmd": "setup", "Install-And-Setup.cmd": "setup", "Setup-Text.cmd": "setup-text", "Start.cmd": "start", "ck3chronicle.cmd": "cli",
    "ck3chronicle-learner-release.cmd": "learner",
    "ck3chronicle-model-release.cmd": "model", "Verify.cmd": "verify", "Open-Logs.cmd": "logs",
    "Startup.cmd": "startup",
}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def relative(value):
    path = PurePosixPath(value)
    if path.is_absolute() or ".." in path.parts or ":" in value or "\\" in value:
        raise ValueError(f"Unsafe archive path: {value}")
    return path


def authenticated(path, expected):
    if digest(path) != expected:
        raise ValueError(f"Input changed: {path}")
    return path


def install_wheel(wheel, runtime):
    """Install authenticated wheel payloads using wheel's purelib/data scheme."""
    installed = {}
    with zipfile.ZipFile(wheel) as archive:
        records = [n for n in archive.namelist() if n.endswith(".dist-info/RECORD")]
        if len(records) != 1:
            raise ValueError("Wheel must have exactly one RECORD")
        rows = {row[0]: row for row in csv.reader(io.StringIO(archive.read(records[0]).decode()))}
        for member in archive.infolist():
            if member.is_dir():
                continue
            name = relative(member.filename)
            payload = archive.read(member)
            row = rows.get(member.filename)
            if row is None:
                raise ValueError(f"Unrecorded wheel member: {name}")
            if row[1]:
                expected = "sha256=" + base64.urlsafe_b64encode(hashlib.sha256(payload).digest()).rstrip(b"=").decode()
                if row[1] != expected or int(row[2]) != len(payload):
                    raise ValueError(f"Wheel RECORD mismatch: {name}")
            elif member.filename != records[0]:
                raise ValueError(f"Missing wheel member hash: {name}")
            if name.parts[0].endswith(".data"):
                scheme = name.parts[1]
                if scheme == "data":
                    target = runtime.joinpath(*name.parts[2:])
                elif scheme in ("purelib", "platlib"):
                    target = runtime.joinpath("Lib", "site-packages", *name.parts[2:])
                else:
                    raise ValueError(f"Unsupported wheel scheme {scheme}; request producer disposition")
            else:
                target = runtime.joinpath("Lib", "site-packages", *name.parts)
            if target.exists():
                raise ValueError(f"Wheel collision: {target}")
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(payload)
            installed[member.filename] = {"path": target.relative_to(runtime.parent).as_posix(), "sha256": digest(target)}
    return installed


def build(plan_path, destination):
    plan = json.loads(plan_path.read_text(encoding="utf-8-sig"))
    label = plan["label"]
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]+", label):
        raise ValueError("Release label must be a safe folder name")
    destination.mkdir(parents=True, exist_ok=True)
    bundle = destination / label
    bundle.mkdir()  # Never overwrite an earlier candidate or existing user data.
    runtime = bundle / "runtime"
    runtime.mkdir()
    runtime_input = plan["runtime"]
    root = Path(runtime_input["root"])
    excluded_runtime = {}
    for name, sha in runtime_input["files"].items():
        rel = relative(name)
        if name.startswith(RUNTIME_EXCLUDED_TREES) or name in RUNTIME_EXCLUDED_FILES:
            excluded_runtime[name] = sha
            continue
        source = authenticated(root.joinpath(*rel.parts), sha)
        target = runtime.joinpath(*rel.parts)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
    # Applies to handler children too; no developer Python/PATH/site-packages fallback.
    (runtime / "python312._pth").write_text(".\nLib\nDLLs\nLib/site-packages\n", encoding="ascii")
    wheels = {}
    for component in ("application", "chardet"):
        value = plan[component]
        wheel = authenticated(Path(value["path"]), value["sha256"])
        wheels[component] = install_wheel(wheel, runtime)
    tool = plan["ripgrep"]
    (bundle / "tools").mkdir()
    shutil.copyfile(authenticated(Path(tool["path"]), tool["sha256"]), bundle / "tools" / "rg.exe")
    shutil.copyfile(authenticated(HERE / "launcher.py", plan["launcher_sha256"]), bundle / "launcher.py")
    for name, sha in plan["gui_files"].items():
        target = bundle.joinpath(*relative(name).parts)
        shutil.copyfile(authenticated(HERE / name, sha), target)
    for name, mode in ENTRY_POINTS.items():
        # %* is normal cmd argument forwarding, without CALL's second expansion.
        executable = "pythonw.exe" if mode == "setup" else "python.exe"
        script = (
            '@echo off\r\nsetlocal\r\n'
            f'"%~dp0runtime\\{executable}" -I -B -X utf8 "%~dp0launcher.py" {mode} %*\r\n'
            'exit /b %errorlevel%\r\n'
        )
        if mode == "setup":
            # Help remains visible in a terminal; normal setup uses the GUI host.
            script = script.replace('setlocal\r\n', 'setlocal\r\nif /I "%~1"=="--help" goto help\r\nif /I "%~1"=="-h" goto help\r\n', 1)
            script += (
                ':help\r\n'
                '"%~dp0runtime\\python.exe" -I -B -X utf8 "%~dp0launcher.py" setup %*\r\n'
                'exit /b %errorlevel%\r\n'
            )
        (bundle / name).write_bytes(script.encode("ascii"))
    for item in plan["documents"] + plan["notices"]:
        if item["destination"] not in PUBLIC_DOCUMENTS:
            raise ValueError(f"Unreviewed public document: {item['destination']}")
        target = bundle.joinpath(*relative(item["destination"]).parts)
        if target.exists():
            raise ValueError(f"Document collision: {target}")
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(authenticated(Path(item["path"]), item["sha256"]), target)
    inventory = {p.relative_to(bundle).as_posix(): digest(p) for p in sorted(bundle.rglob("*")) if p.is_file()}
    if any(relative(name).parts[0] in {"settings", "data"} for name in inventory):
        raise ValueError("settings/ and data/ are reserved for user state, not shipped payloads")
    metadata_path, = (item["path"] for name, item in wheels["application"].items()
                      if name.endswith(".dist-info/METADATA"))
    app_version = BytesHeaderParser().parsebytes((bundle / metadata_path).read_bytes())["Version"]
    manifest = {
        "schema": "ck3chronicle.windows-bundle.v1", "label": label,
        "human_label": plan["human_label"],
        "application": {"version": app_version, **{k: v for k, v in plan["application"].items()
                        if k in ("sha256", "bytes", "application_revision")}},
        "model": {k: plan["model"][k] for k in ("package_id", "manifest_sha256")},
        "learner": {k: plan["learner"][k] for k in ("release_id", "manifest_sha256")},
        "runtime": {"version": runtime_input["version"]},
        "runtime_input_inventory_sha256": hashlib.sha256(json.dumps(runtime_input["files"], sort_keys=True).encode()).hexdigest(),
        "ripgrep": {k: tool[k] for k in ("version", "sha256")},
        "chardet": {k: plan["chardet"][k] for k in ("version", "sha256")},
        "manual_revision": plan["manual_revision"],
        "build_recipe_sha256": digest(Path(__file__)), "input_plan_sha256": digest(plan_path),
        "installed_wheel_members": wheels, "files": inventory,
    }
    (bundle / "release-manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    archive_path = destination / (label + ".zip")
    if archive_path.exists():
        raise FileExistsError(archive_path)
    pending = archive_path.with_suffix(".zip.pending")
    with zipfile.ZipFile(pending, "x", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
        for path in sorted(bundle.rglob("*")):
            if path.is_file():
                info = zipfile.ZipInfo(label + "/" + path.relative_to(bundle).as_posix(), date_time=(2026, 10, 8, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                archive.writestr(info, path.read_bytes())
    with zipfile.ZipFile(pending) as archive:
        scanned = check_public_archive(archive)
    pending.rename(archive_path)
    receipt = {"archive": str(archive_path.resolve()), "sha256": digest(archive_path),
               "public_scan": {"members_scanned": scanned, "private_name_matches": 0},
               "excluded_runtime_inputs": excluded_runtime,
               "bytes": archive_path.stat().st_size, "bundle": str(bundle.resolve()),
               "manifest_sha256": digest(bundle / "release-manifest.json"), "files": len(inventory)}
    (destination / (label + ".receipt.json")).write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(receipt, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    build(args.plan.resolve(), args.output.resolve())
