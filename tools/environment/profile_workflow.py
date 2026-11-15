"""Profile a real Python workflow and its Python subprocesses with cProfile.

Usage: python profile_workflow.py OUTPUT_DIR LABEL -- -m package [arguments]
Outputs are runtime evidence, never product payload. No product files are edited.
cProfile records the executing thread's counts/edges. Python 3.12 monitoring also
records function entry across threads. This is not line/branch/native coverage.
"""
from __future__ import annotations

import cProfile
import hashlib
import json
import os
from pathlib import Path
import pstats
import runpy
import subprocess
import sys
import threading
import time


def main():
    output = Path(sys.argv[1]).resolve()
    label = sys.argv[2]
    target = sys.argv[4:]
    if sys.argv[3] != '--' or not target:
        raise SystemExit('Expected OUTPUT_DIR LABEL -- SCRIPT|-m MODULE|-c CODE')
    output.mkdir(parents=True, exist_ok=True)
    token = f'{os.getpid()}-{time.time_ns()}'
    stem = output / token
    record = dict(label=label, pid=os.getpid(), ppid=os.getppid(),
                  executable=sys.executable, flags=str(sys.flags), cwd=os.getcwd(),
                  argv=target, children=[], thread_starts=[], started=time.time())
    original_popen = subprocess.Popen
    original_thread_start = threading.Thread.start
    wrapper = str(Path(__file__).resolve())

    def start_thread(thread, *args, **kwargs):
        record['thread_starts'].append(thread.name)
        return original_thread_start(thread, *args, **kwargs)

    def popen(args, *pos, **kwargs):
        original = list(map(str, args)) if isinstance(args, (list, tuple)) else args
        entry = dict(original=original, profiled=False)
        if isinstance(original, list) and original:
            exe = Path(original[0]).name.lower()
            if exe in ('python', 'python.exe', 'pythonw.exe') and not kwargs.get('shell'):
                index = 1
                while index < len(original) and original[index].startswith('-'):
                    flag = original[index]
                    if flag in ('-m', '-c'):
                        break
                    index += 2 if flag in ('-X', '-W') else 1
                if index < len(original):
                    args = original[:index] + [wrapper, str(output), label, '--'] + original[index:]
                    entry.update(profiled=True, instrumented=args)
        record['children'].append(entry)
        child = original_popen(args, *pos, **kwargs)
        entry['pid'] = child.pid
        return child

    subprocess.Popen = popen
    threading.Thread.start = start_thread
    profile = cProfile.Profile()
    observed = {}
    monitor_id = None
    if hasattr(sys, 'monitoring'):
        monitor_id = next(i for i in range(6) if sys.monitoring.get_tool(i) is None)
        sys.monitoring.use_tool_id(monitor_id, 'ck3-workflow-observation')

        def entered(code, offset):
            observed[code] = threading.get_ident()
            return sys.monitoring.DISABLE

        sys.monitoring.register_callback(monitor_id, sys.monitoring.events.PY_START, entered)
        sys.monitoring.set_events(monitor_id, sys.monitoring.events.PY_START)
    try:
        profile.enable()
        if target[0] == '-m':
            sys.argv = target[1:]
            runpy.run_module(target[1], run_name='__main__', alter_sys=True)
        elif target[0] == '-c':
            sys.argv = ['-c', *target[2:]]
            exec(compile(target[1], '<string>', 'exec'), {'__name__': '__main__'})
        else:
            sys.argv = target
            if not sys.flags.isolated:
                sys.path[0] = str(Path(target[0]).resolve().parent)
            runpy.run_path(target[0], run_name='__main__')
        record['exit_code'] = 0
    except SystemExit as exc:
        record['exit_code'] = exc.code if isinstance(exc.code, int) else (0 if exc.code is None else 1)
        raise
    except BaseException as exc:
        record.update(exit_code=1, exception=f'{type(exc).__name__}: {exc}')
        raise
    finally:
        profile.disable()
        if monitor_id is not None:
            sys.monitoring.set_events(monitor_id, 0)
            sys.monitoring.register_callback(monitor_id, sys.monitoring.events.PY_START, None)
            sys.monitoring.free_tool_id(monitor_id)
        subprocess.Popen = original_popen
        threading.Thread.start = original_thread_start
        profile.dump_stats(str(stem) + '.pstats')
        rows = []
        files = {}
        for (filename, line, name), (primitive, total, own, cumulative, callers) in pstats.Stats(profile).stats.items():
            rows.append(dict(file=filename, line=line, function=name, calls=total,
                             primitive_calls=primitive, seconds=own, cumulative_seconds=cumulative,
                             callers=[dict(file=k[0], line=k[1], function=k[2], counts=v)
                                      for k, v in callers.items()]))
            if filename not in files and Path(filename).is_file():
                files[filename] = hashlib.sha256(Path(filename).read_bytes()).hexdigest()
        entries = [dict(file=c.co_filename, line=c.co_firstlineno,
                        function=c.co_qualname, first_thread=tid) for c, tid in observed.items()]
        for entry in entries:
            filename = entry['file']
            if filename not in files and Path(filename).is_file():
                files[filename] = hashlib.sha256(Path(filename).read_bytes()).hexdigest()
        record.update(finished=time.time(), functions=rows, source_hashes=files,
                      all_thread_entries=entries, all_thread_monitoring=monitor_id is not None,
                      limitation='cProfile counts/edges: executing thread only. Monitoring: first function entry across threads. No line/branch/native coverage. Wrappers change timing.')
        Path(str(stem) + '.json').write_text(json.dumps(record, indent=2), encoding='utf-8')


if __name__ == '__main__':
    main()
