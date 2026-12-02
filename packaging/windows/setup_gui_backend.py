"""JSON adapter for the Windows Forms presentation, using Pipeline's setup API."""
from __future__ import annotations

import json
from pathlib import Path
import sys
import subprocess


def startup_summary(action, value):
    """Present observed control results without equating task state with health."""
    if value.get('error') or value.get('exit_code'):
        error = str(value.get('error', 'See Details.'))
        try:
            scheduler_error = json.loads(error)
        except (ValueError, TypeError):
            scheduler_error = None
        if isinstance(scheduler_error, dict):
            error = ('Windows Scheduler failed at ' + scheduler_error.get('stage', 'unknown stage')
                     + ' for ' + scheduler_error.get('account', 'this account') + '. See Details.')
        elif len(error) > 240:
            error = 'The control could not confirm completion. See Details; retained state has not been discarded.'
        return 'Startup control needs attention: ' + error
    if value.get('registered') is False:
        return value['message']
    if action == 'register':
        preference = 'enabled' if value.get('enabled_at_sign_in') else 'disabled'
        return f'Startup registered. Future sign-in: {preference}. Workers have not been started. Choose Start now when ready.'
    if action == 'enable':
        return 'Future sign-in startup enabled. An intentionally stopped watcher stays stopped until Start now.'
    if action == 'disable':
        return 'Future sign-in startup disabled. Running workers have not been stopped.'
    if action == 'stop':
        return 'Watcher stopped. The database handler and observer remain available. Choose Start now to resume.'
    lines = ['Workers started.' if action == 'start' else 'Startup registered.']
    registration = value.get('registration', {})
    if registration:
        lines.append('Future sign-in: ' + ('enabled.' if registration['enabled_at_sign_in'] else 'disabled.'))
        if registration.get('maintenance'):
            lines.append('Maintenance is active; inspect Details before starting.')
    for name, observation in value.get('components', {}).items():
        state = observation.get('state', 'unknown')
        inhibited = ' (start suppressed)' if registration.get('inhibited', {}).get(name) else ''
        lines.append(f'{name.capitalize()}: {state}{inhibited}.')
    if value.get('scheduler', {}).get('error'):
        lines.append('Windows Scheduler could not be inspected for this account. See Details; component observations are separate.')
    return ' '.join(lines)


def execute(request):
    from ck3chronicle import config, setup
    config.configure(request.get("config"))
    selected = config.default_config_path()
    operation = request["operation"]
    if operation == "startup":
        action = request["action"]
        if action not in {"register", "update", "status", "start", "stop", "enable", "disable", "maintenance", "remove"}:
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
        if action == 'register' and not completed.returncode:
            value['enabled_at_sign_in'] = bool(request.get('sign_in'))
        value['summary'] = startup_summary(action, value)
        return value
    registration_path = selected.parent / "startup/registration.json"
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
        registration = json.loads(registration_path.read_bytes()) if registration_path.exists() else {}
        return dict(config=str(selected), existing=bool(saved), suggestions=suggested,
                    sign_in=registration.get("enabled_at_sign_in", False),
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
        registration = None
        if "sign_in" in request and registration_path.exists():
            registration = json.loads(registration_path.read_bytes())
            if (Path(registration["bundle"]) != Path(__file__).resolve().parent
                    or Path(registration["config"]) != selected):
                raise ValueError("Use the registered installation and configuration for Setup.")
            if registration["maintenance"] and not registration.get("maintenance_complete"):
                raise ValueError("Registration or maintenance is incomplete. Inspect Startup.cmd status before retrying.")
        result, code = setup.apply_setup(selected, inputs, accepted)
        result["exit_code"] = code
        if result.get("applied") and not code:
            result["locations"] = execute({"operation": "locations", "config": str(selected)})
            if "sign_in" in request:
                preference = request["sign_in"]
                actions = ["register"] if registration is None else ["enable" if preference else "disable"]
                if registration and registration["maintenance"]:
                    actions.insert(0, "update")
                result["startup"] = []
                for action in actions:
                    outcome = execute(dict(operation="startup", config=str(selected),
                                           action=action, sign_in=preference))
                    result["startup"].append(outcome)
                    if outcome["exit_code"]:
                        result["exit_code"] = outcome["exit_code"]
                        break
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
