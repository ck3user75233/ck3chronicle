"""JSON adapter for the Windows Forms presentation, using Pipeline's setup API."""
from __future__ import annotations

import json
from pathlib import Path
import sys
import subprocess


def execute(request):
    from ck3chronicle import config, setup
    config.configure(request.get("config"))
    selected = config.default_config_path()
    operation = request["operation"]
    if operation == "startup":
        action = request["action"]
        if action not in {"register", "status", "start", "stop", "enable", "disable", "maintenance", "remove"}:
            raise ValueError("Unknown startup control")
        bundle = Path(__file__).resolve().parent
        command = [str(bundle / "runtime/python.exe"), "-I", "-B", "-X", "utf8",
                   str(bundle / "startup.py"), "--config", str(selected), action]
        if action == "register" and request.get("sign_in"):
            command.append("--sign-in")
        completed = subprocess.run(command, capture_output=True, text=True, encoding="utf-8",
                                   creationflags=subprocess.CREATE_NO_WINDOW)
        value = json.loads(completed.stdout)
        value["exit_code"] = completed.returncode
        return value
    if operation == "locations":
        from ck3chronicle.runtime_logging import runtime_log_path
        roots = config.paths_for(config.load_config(selected), selected)
        runtime = roots["root_ck3chronicle"]
        database = config.watcher_settings().database
        return dict(config=str(selected), runtime=str(runtime),
                    watcher=str(runtime_log_path(runtime_root=runtime).parent),
                    commands=str(runtime / "logging"),
                    handler=str(runtime_log_path(database=database).parent))
    if operation == "load":
        suggested = setup.suggest_paths()
        inventory = setup.model_choices()
        saved = config.load_config(selected) if selected.exists() else {}
        diagnosis = setup.diagnose(saved, selected) if saved else {}
        inputs = {} if saved else dict(suggested.get("candidates", {}))
        if not saved and request.get("data_root"):
            inputs["data_root"] = request["data_root"]
        document, _, preview = setup.prepare(selected, inputs)
        return dict(config=str(selected), existing=bool(saved), suggestions=suggested,
                    models=inventory, saved=diagnosis, defaults=document, preview=preview)
    if operation == "paths":
        roots = {}
        for field in setup.EXTERNAL:
            value = request["inputs"].get(field, "")
            if not value or not Path(value).is_absolute():
                raise ValueError("Choose a full folder path for " + field)
            roots[field] = Path(value)
        return dict(findings=setup.inspect_paths(roots))
    if operation in {"preview", "apply"}:
        inputs = dict(request["inputs"])
        inputs["ripgrep"] = str(Path(__file__).resolve().parent / "tools/rg.exe")
        accepted = request.get("accepted", [])
        if operation == "preview":
            _, _, result = setup.prepare(selected, inputs, accepted)
            return result
        result, code = setup.apply_setup(selected, inputs, accepted)
        result["exit_code"] = code
        if result.get("applied") and not code:
            result["locations"] = execute({"operation": "locations", "config": str(selected)})
        return result
    if operation == "doctor":
        return setup.diagnose(config.load_config(selected), selected)
    raise ValueError("Unknown setup operation")


if __name__ == "__main__":
    try:
        value = execute(json.load(sys.stdin))
        print(json.dumps(value, ensure_ascii=False))
    except Exception as exc:
        print(json.dumps({"error": str(exc)}, ensure_ascii=False))
        raise SystemExit(1)
