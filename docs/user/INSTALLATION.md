# Installation and launch

Application **0.0.3**, Windows x64. Setup connects ck3chronicle to your game and
chooses where to keep settings and diagnostic history. Start observation after
setup to protect the output of your next CK3 session.

## Verify and extract the bundle

Obtain the whole versioned ZIP and its separately supplied SHA-256 receipt.
Compare that hash, then extract to a short, final folder of your choice (for
example `C:\CK3Chronicle`). That folder is the installation: setup keeps the
application there. Keep its CMD files, runtime, tools, docs, notices and manifest
together. Open the directory containing `Setup.cmd`; some extractors add an
extra enclosing directory. For example, extracting into `C:\CK3` can produce
`C:\CK3\<bundle label>\Setup.cmd`. That inner directory is the application
folder; `runtime\share\ck3chronicle` stays beneath it.

A short destination reduces path length but does not prove a Windows copy will
succeed. Verify the actual extracted or copied folder before setup. If Windows
reports a partial copy or path error, retain the exact source, destination and
error, choose a new shorter destination, and extract the complete ZIP again.
From PowerShell in the application folder, run:

```powershell
.\Verify.cmd
.\Setup.cmd
```

`Verify.cmd` checks files against the included manifest; it does not provide an
independent signature of origin. The bundle supplies Python, chardet, ripgrep
and model/Learner resources. The wizard uses Windows PowerShell 5.1 and the
Windows .NET Framework desktop components. CK3 and its readable logs directory
must already exist; a current `error.log` is optional at setup.

## Choose folders and save settings

Double-clicking `Setup.cmd` also opens the wizard. It has four numbered steps
followed by a completion screen. Use Back/Next to review your choices.

1. **Application and settings.** Check the displayed application folder and
   review its `settings` subfolder. The wizard saves `settings/paths.toml` there.
2. **CK3 folders.** Inspect the game `game` folder, Workshop `content\1158310`,
   local mods, live logs and crashes locations. Use Browse or type full paths.
   Each folder has findings and a **Use this folder** checkbox. Healthy
   suggestions are selected by default. Review and confirm missing or suspicious
   locations; required game/log directory errors block continuation. Optional
   mod/crash locations can produce warnings. Setup reads external folders and
   does not create missing CK3 folders.
3. **Storage and model.** Review the `data` subfolder inside the extracted
   application. It has separate `runtime` and `learner` trees; CK3/mod sources
   stay outside these writable product folders.
   The model dropdown shows authenticated available packages and marks the
   current or recommended choice. Details shows its exact package and manifest
   identities. This choice governs new processing; stored Runs keep their lineage.
   Select **Start automatically when you log into Windows** if desired.
4. **Review and save.** Review all settings, then choose **Save settings**.
   This initializes storage as needed and saves the exact database filename.
   Earlier steps do not save. Cancel before saving exits 130 and leaves settings
   unchanged. During checking/saving, navigation and closing are temporarily
   disabled to avoid an ambiguous interrupted save.

![Folder selection page showing Browse, validation findings and checked Use this folder controls](images/setup-folders-c9-crop.png)

This screenshot is cropped to show folder-selection controls and hide private
paths. Review the local-mod, logs and crashes fields below the crop as well.
Changing a path clears its old selection until **Next** or **Check folders**
rechecks it. A healthy edited path is selected automatically. A deliberately
unselected, unchanged folder stays unselected; Next identifies it for review.
The final Save confirms the displayed choices.

After saving, choose **Launch now** or **Finish without launching**. The first starts all three managed workers with either login preference. On completion, the screen shows settings, database and journal paths, with an
**Open journal folders** button. `Open-Logs.cmd` opens that location later.
Keep the configuration and database paths and the copyable commands.
Expected results are saved settings, an initialized database and an authenticated
model selection. **Check saved settings** runs the read-only doctor. It normally
exits 2 because write access remains *unverified* by that read-only check; read
the individual findings before concluding that setup failed. Correct required
path or model errors using their stated actions. Details retains findings/effects.

## Folder layout and explicit locations

```text
<extracted application>/
  settings/paths.toml
  data/runtime/           database, captured Runs and review evidence
  data/runtime/watch/     Watcher lifecycle journals
  data/runtime/logging/   command journals and per-database handler journals
  data/learner/           Learner working state
  runtime/               bundled Python and application resources
  tools/                 bundled tools
  docs/                  manual
```

Choose the final extraction location before setup. Saved paths are absolute;
setup preserves an existing data location rather than migrating it. Preserve
`settings` and `data` when replacing application files; deleting this extracted
folder also deletes its saved history. Existing installations elsewhere are left
in place.

## Choose explicit locations or use text setup

For a settings file or data folder of your choice:

```powershell
.\Setup.cmd --config 'D:\Chronicle\settings\paths.toml' --data-root 'D:\Chronicle\data'
```

Explicit overrides are available for an existing separately configured setup.
Locations fixed by these arguments appear as text in the wizard. Use that same
`--config` on later commands. Omitting it always selects
`settings/paths.toml` beside the bundle launchers. This default is tied to the
application folder, so it works from another terminal directory too. Relative command arguments resolve from the terminal's working
directory; relative paths inside TOML resolve beside that TOML file.

`Setup-Text.cmd` accepts the same options, using terminal Use/Change/Cancel
questions and an explicit final Apply. The [CLI setup reference](CLI_REFERENCE.md#setup)
describes preview, explicit path acceptance and JSON results.

## Start and stop

For a Windows wizard installation, **Launch now** starts the watcher, handler and
observer. If you finished without launching, open PowerShell in the application
folder and run:

```powershell
.\Startup.cmd start
.\Startup.cmd status
```

A ready handler and running observer and watcher indicate readiness for CK3.
Use `Startup.cmd stop` for the watcher or `Startup.cmd maintenance` for all three
before changing settings. With custom settings put `--config "FULL PATH"` before
the action. See [Windows startup](WINDOWS_STARTUP.md) for login and recovery.

### Foreground installations configured with Setup-Text.cmd

Start observation with your saved configuration, leave its terminal open, then
launch CK3 in your usual way. The watcher normally waits quietly for the configured
process. Start before CK3 so it can observe the session's start and exit.

```powershell
.\Start.cmd --config 'D:\Chronicle\settings\paths.toml'
```

Starting can submit retained pending captures for processing. Raw-log retention
runs on its configured maintenance schedule; it can remove eligible captured logs
independently of ingestion success. By default their retention period is 30 days.
See [processing and retention](CONFIGURATION_REFERENCE.md#automatic-processing-and-raw-log-retention).

Press **Ctrl+C in the watcher's terminal** and wait for the command to return.
This stops observation; CK3 and the database handler have independent lifetimes.
Before changing settings, selecting a model or replacing application files,
also stop that setup's handler:

```powershell
.\ck3chronicle.cmd --config 'D:\Chronicle\settings\paths.toml' runtime-stop
```

`runtime-stop` refuses while the watcher holds its lease. Shutdown can reject
unfinished requests; check their results and stored Runs. A later report or
request can start a handler again. If Ctrl+C fails to return, retain the logs
and avoid changing that runtime's settings; see [Troubleshooting](TROUBLESHOOTING.md).

## Agent reports after Setup

Run Verify.cmd and Setup.cmd as the Windows user who owns the installation.
Save the CK3 paths, history location and desired login preference. Setup resolves
the machine's local CodexSandboxOffline account for read-only reporting and
preserves existing readers. Choose Launch now, or start later via Startup.cmd
start or an enabled Windows login. A fresh database needs a completed CK3 Run.
For existing managed settings, complete maintenance before saving them in Setup. Use the [first report commands](STORED_REPORTING.md#first-reports-after-windows-setup) in the agent session.

## Optional startup at Windows sign-in

Use the managed per-user route in [Windows startup and background controls](WINDOWS_STARTUP.md).
Setup exposes an explicit sign-in choice; Startup.cmd provides start, graceful
stop, enable/disable, status, maintenance and removal. Remove any old Startup-folder
shortcut before registering. Managed external-handler mode requires its handler
task to be running before reports or ingestion.

## Revisit settings, move the application or recover a save

For an existing managed setup, run `Startup.cmd maintenance` and confirm success before changing settings. Then open Setup with
the same configuration. A fresh setup with separate data is independent of
another setup. Review and save only intended changes. Repeat setup preserves
the database, captures, review evidence, selected model and unrelated settings;
it rewrites TOML formatting/comments. Setup is not a data-move tool. Moving
application files leaves data in its configured location; rerun setup to update
the bundled ripgrep path.

A save failure can leave reported effects. Keep its returned database path and
inspect those effects before retrying. If initialization succeeded before saving
settings failed, retry using that exact file with `.\Setup.cmd --config 'FULL PATH'
--database 'EXACT RETURNED FILE'` and the same roots. Do not delete the data
directory or guess another database. [Troubleshooting](TROUBLESHOOTING.md)
explains interrupted setup and locks.

Launcher failures exit 1; application commands retain their own exit codes.
Removing the extracted application folder leaves separately stored history in
place. Preserve data you still need, including native review files and captures.

[Continue to Everyday workflows](WORKFLOWS.md) · [Manual contents](README.md)
