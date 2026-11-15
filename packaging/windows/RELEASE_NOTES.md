# ck3chronicle 0.0.3 — release notes

## v74 Windows package — 11 November 2026

- v74 classification package with matcher-v4, parser 1.9 and typed NULL support.
- One early playset attempt at about three minutes, then one error.log capture
  at observed exit; short sessions retain available same-session exit context.
- Reports consume stored definitions and values. Single and window reports share
  defaults of 5 diagnostics, 3 whole mods, 20 files and 5 syntax files, complete
  selected-file inventories, native evidence and reports.zip.
- Setup offers foreground or managed background mode and preserves saved choices.
  Startup.cmd provides registration, sign-in, health, graceful stop/restart and
  maintenance controls, with bounded empty/all-zero status recovery.
- Application, settings, history and journals stay inside the extracted folder.
  Existing runtime, search-tool and license-notice payloads are preserved.

The manifest identifies the exact application wheel and manual edition.
The r2 bundle adds [fresh-machine instructions](START-HERE.txt) that open in
Notepad. Application, runtime, tools and model bytes match the v74 r1 bundle.

## Windows distribution changes — 14 October 2026

Setup runs from the extracted application folder. Settings and saved history
default to its `settings` and `data` subfolders. **Open-Logs.cmd** opens the
journal location, and setup shows both Watcher and handler/command journal paths.
The application wheel, model, Learner and dependency payloads are unchanged.

## Application changes

- The handler retains **1,024 completed public-request results**. Outstanding
  requests are excluded from completed-result eviction. Stored Runs and
  content-hash deduplication remain independent of this temporary cache.
- `ingest --package-id` help clarifies that omission uses the saved configured
  model pin. Model selection behavior is unchanged.

## Manual edition: 14 October 2026

The [user manual](docs/user/README.md) begins with Product Version, Introduction
and Orientation, followed by installation, everyday workflows and detailed
references. It covers application **0.0.3**. Examples use portable paths;
replace them with your selected settings and data locations. The manifest's
`manual_revision` and document hashes identify the included edition.

## Data and component information

Raw-log retention defaults to 30 days from capture and operates independently of
successful ingestion. Disabled ingestion with enabled retention remains valid.
Stored diagnostic history and native review shards are preserved. An unavailable
request result alone does not establish whether ingestion succeeded; inspect
stored history and the [request-result guidance](docs/user/CLI_REFERENCE.md#request-results-and-stored-ingestion).

See [third-party notices](THIRD_PARTY_NOTICES.md) for component notices and
provenance status. Preserve the archive as supplied; use a new folder for another
build. Preserve the old `settings` and `data` directories and their recorded paths
until an explicit migration has been completed.

[Manual contents](docs/user/README.md)
