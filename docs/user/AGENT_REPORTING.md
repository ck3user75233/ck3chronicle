# Running reports from a local Windows agent

Your local agent runs under your Windows credentials. Its sandbox can independently restrict starting scheduled tasks, opening the handler's reporting pipe, and writing report or journal files. Use the same extracted installation and saved settings for startup and reporting.

| Who starts the workers? | What to do |
| --- | --- |
| Your agent can run the registered startup task | After Setup, have it run `.\Startup.cmd start` from the installation under the account that registered the tasks. Check `.\Startup.cmd status`, then run the reports. |
| You start the workers, or Windows starts them at login | Choose **Launch now** in Setup, run `.\Startup.cmd start`, or use enabled login startup. Once the handler is ready, have the agent run the reports directly. This works with a sandbox that allows local pipe access but restricts starting tasks. |

**Run the reports.** In an agent-writable folder, use the first PowerShell block in the [stored reporting guide](STORED_REPORTING.md#first-reports-after-windows-setup). It runs `report-single latest` and `report-window --latest 3` over the default read-only reporting pipe. Use the same installed launcher and settings as the running handler. If the database is new, let a CK3 Run finish processing first.

**How access works.** The registered task runs under its configured Windows identity regardless of who requests the start. The handler opens the reporting pipe at startup when its saved configuration includes at least one reporting reader. Windows permits the handler owner and the configured readers to connect, subject to the caller's sandbox rules. Ordinary Windows Setup looks up the local CodexSandboxOffline account when present. A report request uses the running handler and leaves worker startup to the managed launcher.

**If the connection fails.** For an absent pipe, check managed status, the configuration path and whether the handler has loaded the reporting settings. For access denied, check the identity with `whoami /user` in the agent shell and read the command's diagnostic. If the handler already permits your identity, check whether the sandbox allows the pipe connection. A saved reader grant cannot override a sandbox restriction. If a local reader grant is needed, follow the [one-time named-account procedure](STORED_REPORTING.md#reporting-from-another-windows-account). An error naming an output or journal folder calls for a writable path. Separate Windows logons and remote sessions fall outside the tested workflow.
