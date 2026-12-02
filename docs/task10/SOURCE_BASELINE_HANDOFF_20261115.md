# Source baseline handoff — 15 November 2026

Action 0 of the alpha cleanup plan is complete. Owner-run Git operations preserved
the current local development source on `codex/alpha-cleanup` and verified its
remote commit. TREK-9 **CMT-471** records the completed checkpoint and limitations.

| Item | Result |
| --- | --- |
| Remote | `https://github.com/ck3user75233/ck3chronicle.git` |
| Working branch | `codex/alpha-cleanup` |
| Verified checkpoint | `9969fb4fb35d781ca88178821dd948b9f6b1f221` |
| Parent / prior main | `26fa154a6c64a224b343c6abb9b78e693ca4535e` |
| Checkpoint tree | `3957e1e75cb0bc4e91d293d77337eaae2d0ccf68` |
| Included changes | 218 files: 138 added, 80 modified; no file deletions |
| Remote comparison before checkpoint | Local main and fetched remote main identical; 0/0 divergence |
| Publication | Normal branch push followed by independent matching `ls-remote` readback |

Three of the original 221 candidate paths were line-ending-only differences and
were unchanged after Git normalization. No reset, force-push or main merge occurred.
The working tree was clean immediately after publication. This handoff and its
coordination pointers were written afterward and require a subsequent reviewed
documentation commit; they are not claimed to be part of the checkpoint above.

## Team startup

All teams using `C:\Users\nateb\Documents\ck3chronicle` share its current branch.
They do not each need to switch branches. Read root `AGENTS.md`, refresh the
assigned Trekker record through the protected helper, then check the branch once:

```powershell
git -C 'C:\Users\nateb\Documents\ck3chronicle' branch --show-current
```

Expected result: `codex/alpha-cleanup`. If it differs, report it to Pipeline before
editing; do not switch the shared checkout independently. Continue only the
Owner-assigned component work. Pipeline remains the sole Git executor for this
cleanup assignment. Other teams deliver their changes and evidence through their
existing records; this handoff does not dispatch new work.

For a new machine, clone the branch explicitly:

```powershell
git clone --branch codex/alpha-cleanup https://github.com/ck3user75233/ck3chronicle.git
```

A separately authorized worktree or existing clone has its own checked-out branch.
Its HEAD must contain the checkpoint; a different task branch is acceptable only
when authorized and based on that checkpoint or a descendant. Do not reset an
existing clone or merge unrelated work automatically. A read-only ancestry check:

```powershell
git merge-base --is-ancestor 9969fb4fb35d781ca88178821dd948b9f6b1f221 HEAD
```

Exit 0 means the checkpoint is included. Use this from the intended clone/worktree.
No repeated source hashing or writer-coordination campaign is required; the Owner
confirmed this was the only active task during synchronization.

## Source transfer boundary

The purpose is continuing application and Learner development on another machine.
Generated v74 models, release ZIPs, installed runtimes, private captured logs,
databases, reports, training data and local environments need not be committed.
Exact reproduction of the current v74 release is not a prerequisite for this
source checkpoint. Reusable source, tests, build tooling and configuration templates
are included; machine-specific configuration and generated output remain ignored.

Metadata checks found all 47 learner-declared/shared source inputs and all 453
declared package data inputs tracked or included in the checkpoint; 20 reusable
test files are tracked. These checks do not claim fresh-machine runtime acceptance
or exhaustive review of every nested scratch helper. The earlier packaging-selector
observation is a release-configuration issue, not GitHub controlling the local app.

## Evidence and remaining work

Local retained evidence is outside `.codex-tmp`, under
`C:\Users\nateb\Documents\ck3chronicle\.ck3chronicle\wip\alpha-cleanup\`:

- `source-synchronization-receipt.json`: exact included paths, commit and clean-state result.
- `owner-sync-receipt.json` and `owner-sync-20261115-114428-834/commands.jsonl`:
  successful push and remote readback.
- `owner-fetch-receipt.json`, `staging-reconciliation.json` and
  `IGNORED_ITEMS_REVIEW.txt`: remote comparison, line-ending explanation and ignore review.
- `preservation-manifest.json`: separately retained local build inputs; not an off-machine backup.
- Existing draft graph, extractor scripts and `raw-traces/`: preliminary Action 1 evidence.

Action 1 remains unfinished: bind and complete the shared mechanical graph against
this source baseline, with supported routes, dynamic/resource/subprocess/native
edges and explicit unresolved targets. Advisory's ownership interpretation follows
that evidence under the cleanup plan. Packaging/build repairs and final installed
acceptance remain their owning assignments. No final wheel/ZIP, production activation
or deferred `.codex-tmp` cleanup is delivered or authorized by this checkpoint.
