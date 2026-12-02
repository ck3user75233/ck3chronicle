# Install ck3chronicle for Windows

**New machine:** open [START-HERE.txt](START-HERE.txt) for the complete
extract, setup, startup and first-report instructions. It opens in Notepad;
Python, Git and developer tools do not need to be installed separately.

This v74 bundle includes optional [managed sign-in and background controls](docs/user/WINDOWS_STARTUP.md).
Use Startup.cmd for that route; the foreground instructions below remain available
for on-demand mode. Before upgrading a managed installation, run Startup.cmd
maintenance and confirm success.

Application **0.0.3**, Windows x64. Read [Product Version, Introduction and
Orientation](docs/user/README.md) to understand the product. Follow the
[installation guide](docs/user/INSTALLATION.md) for prerequisites, folder choices,
launch and optional Windows sign-in startup.

Compare the ZIP hash with its separate receipt, then extract the whole ZIP to a
short final folder. This extracted folder is the installation; settings and data
use organized subfolders inside it. Open the folder containing `Setup.cmd`, which
may be inside an extra directory made by your extractor. Keep `runtime`, `tools`,
docs and launchers together. Short paths reduce length; successful extraction or
copy still needs verification at the actual destination. Retain exact paths and
errors if Windows reports a partial copy. From PowerShell in the application folder:

```powershell
.\Verify.cmd
.\Setup.cmd
```

Select **Start automatically when you log into Windows** to start the watcher,
handler and observer at login. Save settings to apply the preference. Choose
**Launch now** to start all three immediately with either preference, or
**Finish without launching** to leave them unstarted. Use `Startup.cmd status`
to inspect this installation and `Startup.cmd start` to launch it later.

For agent reports, Setup enrolls the local CodexSandboxOffline account. Follow the [single and window report examples](docs/user/STORED_REPORTING.md#first-reports-after-windows-setup) after the handler is ready and a Run has been stored.

For foreground operation use Setup-Text.cmd with on-demand hosting, then Start.cmd.

If you chose a different configuration file, pass `--config 'FULL PATH'` to
Setup, Start and every later application command. For the application CLI the
option precedes its subcommand. Launch CK3 normally after starting observation.

For an existing foreground setup, stop its watcher with Ctrl+C and wait for it to return,
then run `.\ck3chronicle.cmd --config 'FULL PATH' runtime-stop` before changing settings
or replacing files. Use that setup's exact configuration. A fresh setup with
separate data is independent of other setups.

Preserve the `settings` and `data` subfolders when upgrading. Deleting the whole
application folder deletes its saved history too.

Continue with [everyday workflows](docs/user/WORKFLOWS.md).
[Release notes](RELEASE_NOTES.md) and [third-party notices](THIRD_PARTY_NOTICES.md)
describe this bundle. [Manual contents](docs/user/README.md).
