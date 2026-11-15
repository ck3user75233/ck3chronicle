param(
    [string]$Run = 'latest',
    [string]$OutputDirectory,
    [string]$AgentNotes,
    [string]$Runtime,
    [switch]$RenderOnly
)
$ErrorActionPreference = 'Stop'
$reportRepo = Split-Path -Parent $PSScriptRoot
if (-not $Runtime) {
    # Current owner-activated installation. Override explicitly after a runtime switch.
    $Runtime = Join-Path $reportRepo '.ck3chronicle/installations/watcher-runtime-r4e-snapshots-20261028'
}
$reportPython = Join-Path $Runtime 'runtime/python.exe'
if (-not (Test-Path -LiteralPath $reportPython)) { throw 'Reporting runtime unavailable. Supply -Runtime with the active installation directory.' }
$reportArguments = @('-I', '-B', '-X', 'utf8', (Join-Path $PSScriptRoot 'single_run_report/run.py'), '--runtime', $Runtime, '--run', $Run)
if ($OutputDirectory) { $reportArguments += @('--output', $OutputDirectory) }
if ($AgentNotes) { $reportArguments += @('--notes', $AgentNotes) }
if ($RenderOnly) { $reportArguments += '--render-only' }
& $reportPython @reportArguments
if ($LASTEXITCODE -ne 0) { throw "Single-run report failed (exit $LASTEXITCODE). See the displayed error and report logs." }
