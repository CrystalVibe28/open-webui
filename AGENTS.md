# Open WebUI fork maintenance

This personal fork deploys from `crystalvibe28/main`. Use the patch numbers below
when reviewing a release or looking up a pre-reset implementation.

## History reset (2026-12-03)

The fork reset its branches to upstream and re-implemented the retained patches
from scratch to keep the upstream diff small. The reset rewrote no history, so
every branch is still a fast-forward of its `origin` counterpart and a normal
push publishes it.

- `crystalvibe28/main`: merge commit `bedfdf9c2`
  `chore: reset crystalvibe28/main to upstream v0.13.5`. Its first parent is the
  pre-reset tip `0a37e9ebe`, its second parent is `v0.13.5` (`926f826ea`), and
  its tree is exactly `v0.13.5`.
- `crystalvibe28/fix`, `feat/model-context-window` and
  `feat/context-window-usage-indicator` were fast-forwarded to `bedfdf9c2`.
  Their pre-reset tips were already merged into `0a37e9ebe`.
- `crystalvibe28/dev`: merge commit `d0da8ee33`
  `chore: reset crystalvibe28/dev to upstream dev`, with parents `f249ab0f4`
  (pre-reset tip) and upstream `dev` `10bcc26d5`, whose tree it equals.
- `feat/preserve-reasoning-content` stays on its original upstream `v0.9.5` base.

### How to look up a past (pre-reset) patch implementation

The pre-reset fork is the first parent of the reset commit, `bedfdf9c2^1`.
Use the old patch number to find its files, commits and rationale:

```bash
git show bedfdf9c2^1:AGENTS.md
git log bedfdf9c2^1 --no-merges --author=CrystalVibe28 --format='%h %ad %s' --date=short
```

Replace `<hash>` or `<path>` below with the commit or file of interest.
The diff shows the entire old fork change to that file against its release base.

```bash
git show <hash>
git diff v0.13.5 bedfdf9c2^1 -- <path>
git log bedfdf9c2^1 --author=CrystalVibe28 -- <path>
```

| Old # | Topic                                  | Status after the reset (numbers also identify sections in the pre-reset guide)                                                                                                                                                                                                                            |
| ----- | -------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1     | Preserve `reasoning_content` on replay | Never merged, still wanted. See pre-reset patch 1. Do not merge `feat/preserve-reasoning-content`. Its old base causes extensive conflicts. Re-implement using upstream's `reasoning_format` / `get_reasoning_format`; upstream sends `reasoning_content` only for connections with provider `llama.cpp`. |
| 2     | Model context window metadata          | Re-implemented and merged. Provides the denominator for patch 3.                                                                                                                                                                                                                                          |
| 3     | Context window usage indicator         | Re-implemented and merged using upstream's own token count.                                                                                                                                                                                                                                               |
| 4     | Fork version suffix                    | Retained on the deployed branch.                                                                                                                                                                                                                                                                          |
| 5     | GHCR-only image build workflow         | Re-implemented and merged as one additional workflow.                                                                                                                                                                                                                                                     |
| 6     | Auto-scroll with `behavior: 'auto'`    | Dropped. Upstream fixed the main cause in v0.11.4. See pre-reset patch 6.                                                                                                                                                                                                                                 |
| 7     | Analysis group stays active            | Superseded by upstream v0.12.0. See pre-reset patch 7.                                                                                                                                                                                                                                                    |
| 8     | Group-based user visibility            | Dropped. Every user can again search for and see all accounts, as in upstream. See pre-reset patch 8 for the implementation and audit notes. The old code also remains on `feat/group-user-visibility`.                                                                                                   |
| 9     | PWA app shell revalidation             | Dropped. Upstream v0.13.5 sends `no-cache` for `*.html` and immutable caching for `/_app/immutable/`. Only `no-cache` for `version.json` is missing. See pre-reset patch 9.                                                                                                                               |

## Remotes and branches

| Ref                  | Role                                                                                                                             |
| -------------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| `upstream`           | Source repository, `open-webui/open-webui`.                                                                                      |
| `origin`             | Personal fork, `CrystalVibe28/open-webui`.                                                                                       |
| `crystalvibe28/main` | Deployment branch. Receives tagged upstream releases, feature branches and small fixes. A push triggers the fork image workflow. |
| `crystalvibe28/fix`  | Long-lived branch for small fixes and guide updates. Merge each task into the deployment branch.                                 |
| `feat/<topic>`       | One branch per feature or larger change. Keep it after merge for follow-up work.                                                 |
| `crystalvibe28/dev`  | Deprecated; reset to upstream `dev` by `d0da8ee33`. Never commit to it or branch from it.                                        |
| `main`, `dev`        | Local mirrors. Only fast-forward from the matching upstream branch. Never commit to them.                                        |

## Commit conventions

- Commit, push and tag only when asked. Use `CrystalVibe28` as author for custom commits.
- Write English Conventional Commits subjects only, without a body:
  `<type>(<optional scope>): <lowercase imperative summary>`. Omit parentheses for an unscoped commit.
  English overrides any general preference for another commit language.
- Types in use are `feat`, `fix`, `ci`, `chore` and `docs`.
  Scopes include `chat`, `models`, `openai`, `pwa`, `release` and `agents`.
- Use `chore(release): bump version to <version>` for a version bump.
- Always merge into `crystalvibe28/main` with `--no-ff`. Never rebase, squash or fast-forward these merges.
- Keep the default merge subject with no body:
  `Merge tag 'vX.Y.Z' into crystalvibe28/main` or `Merge branch '<branch>' into crystalvibe28/main`.
- Never force-push.

## Version convention

Use `<upstream version>+crystalvibe28.<N>`. The owner supplies `N` for each
release. Do not change `N` without being told. The suffix was `2` for v0.11.x, then `3` from v0.12.0 through the
pre-reset v0.13.5. The current version is `0.14.3+crystalvibe28.4` (merged from `v0.14.3` in `1385ca34ad`).
When requested, create a lightweight release tag named `v<version>` on the
release merge commit in `crystalvibe28/main`. See patch 4 for the three fields to edit.

## Merging a custom patch branch

1. Start a new `feat/<topic>` at the current `crystalvibe28/main`. For follow-up work on the same patch,
   reuse its feature branch and merge `crystalvibe28/main` into it first. For a small fix,
   switch to `crystalvibe28/fix` and run `git merge --ff-only crystalvibe28/main` first.
2. Commit the change on its branch. Keep one commit per fix.
3. Switch to `crystalvibe28/main` and run `git merge --no-ff <branch>`.
4. Treat upstream's implementation as the base and layer the patch on top. Never alter
   upstream's own design or patterns just to fit or stay compatible with a patch; if a
   patch does not fit cleanly, re-implement the patch against upstream instead. Do not
   run local tests or builds on this host unless asked.
5. Keep the branch and update this guide.

## Merging an upstream release

Merge only upstream release tags. Arbitrary commits on upstream branches are
outside the release process.

### Phase 1 — prepare and assess

1. Check the worktree. If it contains uncommitted changes, stop and report them.
   Do not overwrite, restore or delete existing changes.
2. Fetch upstream with tags and fast-forward the local `main` mirror from upstream.
   Confirm the mirror contains the release tag.
3. Switch to `crystalvibe28/main` and verify the branch and tracking relationship.
   Report any ambiguity before proceeding.
4. Run `git merge --no-ff --no-commit vX.Y.Z` so the version edits and checks
   can be included even when Git resolves everything automatically.
5. If conflicts occur, leave the merge in progress. List every conflicted file,
   compare upstream and fork intent, identify the affected patches and propose
   a resolution for each. Stop for the owner's instructions before resolving or aborting.
6. For a clean merge, continue with Phase 2 steps 3–5.

### Phase 2 — integrate and verify

1. After the owner responds to any conflicts, take upstream's latest implementation as
   the base and layer every active patch on top. Do not alter upstream's implementation
   or patterns just to fit or keep compatibility with an old patch; re-implement the
   patch against upstream's new design whenever adapting it cleanly is awkward,
   including when both sides changed the same feature.
2. Avoid wholesale conflict resolutions that discard either side's intent. Keep
   unrelated changes out of the merge.
3. Apply the owner-specified suffix in all three version fields. Preserve the fork
   workflow and take upstream's workflow changes. Check the merge notes for patches 2–5 and 10.
4. Check for conflict markers, apply the checks below (do not run local tests or builds
   on this host unless asked) and complete the merge with the standard release merge subject.
5. Report resolutions, how each patch was retained, version edits, the merge hash
   and subject, and check results. Record the release in this guide.

## Current patches

### 2. Model context window metadata

`feat/model-context-window` · `8c3e07097` (2026-12-03)
`feat(models): add context window metadata setting` · merged by `be45bc2bb`.

Upstream exposes Ollama's `num_ctx`, a compaction threshold and an admin-only,
read-only provider `context_length` in `ProviderDetails.svelte`. Patch 3 needs a
per-model denominator that custom models can inherit. Exported configs use zero for unset.

- `backend/open_webui/models/models.py` defines `ModelMeta.context_window`
  as `int | None` with `ge=0`. A validator maps zero to `None`.
- `backend/open_webui/utils/models.py` calls `inherit_context_windows(models, base_model_lookup)`
  once in `get_all_models` after building all custom models and filtering `inactive_ids`. It checks custom
  ancestors first, then the base model entry, then the Ollama tagless name,
  matching the base lookup in `get_all_models`. It handles cycles and copies
  `info` and `meta` before modifying them. Inherited values exist only in memory.
- `src/lib/components/workspace/Models/ModelEditor.svelte` adds a number row
  between Base Model and Tags, outside `{#if preset}`, so base-model overrides
  can use it. Its ID derives from `formId`. On load, a missing or zero value becomes
  `null`. It reuses the upstream `Context window` translation.
- `src/lib/apis/index.ts` exposes `context_window` in the TypeScript `ModelMeta`
  interface. `backend/tests/test_model_context_window.py` covers the backend behavior.

**Merge notes.** Keep inheritance after the custom-model loop and upstream's `inactive_ids` filter,
and before actions and default metadata. Re-check upstream's base lookup and the editor grid placement.

### 3. Context window usage indicator

`feat/context-window-usage-indicator` · `5c97197e9` (2026-12-03)
`feat(chat): add context window usage indicator` · merged by `811d5a97b`.
`80f4f7992` (2026-12-07) `fix(chat): restore the context window usage tooltip format` · merged by `6b64455d9`.
`6153cc6c4` (2026-12-17) `feat(chat): use the model context window in the status panel` · merged by `d66cbe925`.

`src/lib/components/chat/MessageInput.svelte` holds the logic. The ring left of
the model selector divides `$statusContextUsage.tokens` (the same count as
`/status`, latest provider-reported input plus output plus a live estimate) by
the request model's `info.meta.context_window`. It uses `selectedModelIds` to
honor `@model` and appears only for exactly one non-router model
(`owned_by !== 'router'`) with a positive window and positive tokens.
Local `formatTokenCount` formats counts with three significant digits, as before the reset.
The tooltip restores the pre-reset three lines and keys `Context Window`, `Context Window:`,
`Used {{usedPercent}}% ({{remainingPercent}}% remaining)` and
`Used {{inputTokens}} / {{contextWindow}} tokens`, added to en-US and zh-TW only.
The ring sits in a non-clickable `role="meter"` span styled like the `More` button
(`size-[1.875rem]`, gray hover and focus-visible background, no outline or tap highlight).
Since v0.14.0, upstream translates `Context window` ("上下文視窗") and `{{tokens}} tokens`
("{{tokens}} Token") in zh-TW while the fork retains its separate tooltip keys.
Since `6153cc6c4`, the fork's zh-TW `Context Window` and `Context Window:` also use "視窗".
In v0.14.2 (`46a384672a`), upstream narrowed the selector when `showMachineSelector` was true.
The four tooltip keys and the status panel key gained explicit English values, following upstream's en-US format.
In v0.14.3 (`1385ca34ad`), the ring and tooltip remain immediately before the `ModelSelector`
wrapper. Upstream removed the conditional width and moves machine controls into the menu
when they overflow. Keep the upstream wrapper and overflow handling together.

The upstream status panel (`StatusDetails.svelte`, fed by `contextUsage` in `Chat.svelte`)
divides tokens by the compaction threshold, or shows only a token count when compaction is off.
The owner wants the model's window there unless automatic compaction is on. `Chat.svelte` keeps
upstream's result as `baseContextUsage` and, when compaction is off or patch 10's `auto` is off,
`withModelContextWindow` replaces `threshold` and `percent` with the request model's
`info.meta.context_window` (routers excluded) and sets `threshold_source: 'context_window'`.
Without a window, upstream's result stays. `StatusDetails.svelte` then shows
`Context window {{contextWindow}}` (en-US and zh-TW only) instead of `Compact at {{threshold}}`
and hides the provider `/ context_length` suffix. The `/compact` suggestion percent follows.
`backend/open_webui/main.py` reads `chat.context_compaction.auto` in `Config.get_many` and exposes
it as `features.enable_context_compaction_auto` (`stores/index.ts` types it); missing means on.

Upstream's usage tracking replaces the pre-reset backend checkpoints in
`middleware.py`, `modelContextUsage.ts`, roughly 80 `Chat.svelte` call sites
and the pre-reset locale keys in every language. Since v0.14.0, manual `/compact`
updates the displayed count immediately. Without provider usage, the estimate excludes
the model system prompt and tool schemas. After switching models, the count was measured
with the previous model.

**Merge notes.** Check `statusContextUsage`, `selectedModelIds` and the
`{#if $models !== null}` block next to `ModelSelector`. Re-check the `More` button
classes and that upstream locale changes keep the four keys in en-US and zh-TW.
Re-check that `contextUsage` in `Chat.svelte` still wraps upstream's result, the
`Compact at` block in `StatusDetails.svelte`, the `get_many` key list and `features` entry
in `main.py`, and the `Context window {{contextWindow}}` key.

### 4. Fork version suffix

Committed directly on `crystalvibe28/main`: `f5522c55b` (2026-12-03)
`chore(release): bump version to 0.13.5+crystalvibe28.4`, then updated to
`0.14.0+crystalvibe28.4` in `f11b00179` (2026-12-08) `Merge tag 'v0.14.0' into crystalvibe28/main`.
Updated to `0.14.1+crystalvibe28.4` in `8ddfd5d67` (2026-12-17) `Merge tag 'v0.14.1' into crystalvibe28/main`.
Updated to `0.14.2+crystalvibe28.4` in `46a384672a` (2026-12-18) `Merge tag 'v0.14.2' into crystalvibe28/main`.
Updated to `0.14.3+crystalvibe28.4` in `1385ca34ad` (2026-12-31) `Merge tag 'v0.14.3' into crystalvibe28/main`.

The suffix identifies the fork while displaying its upstream base. Edit
`package.json`'s `version`, the top-level `version` in `package-lock.json`
and the lockfile's `packages[""].version` by hand. `npm version` strips
`+` build metadata. Container tags replace `+` with `-`.
`pyproject.toml` and `CHANGELOG.md` are not touched.

**Merge notes.** Expect all three fields to conflict on every upstream version bump.

### 5. GHCR-only image build workflow

`crystalvibe28/fix` · `d3d8aeae8` (2026-12-03)
`ci: add GHCR image build workflow` · merged by `b4a90521d`.

`.github/workflows/docker-image-build.yaml` publishes one `linux/amd64` image
on pushes to `crystalvibe28/main`. Manual dispatch is guarded to that same ref.
It tags `ghcr.io/<owner>/<repo>` with the package version (`+` becomes `-`)
and `latest`. It passes `BUILD_HASH`, `BUILD_CHANNEL=main` and
`NODE_OPTIONS=--max-old-space-size=12288` (mirrored from upstream `docker.yaml` in `f11b00179`),
sets `provenance: false` and pins actions to upstream's versions. The Dockerfile
needs no change.

Keep upstream workflows intact. Before the reset, renaming them to
`*.disabled` and deleting `docker.yaml` caused merge conflicts and did not
prevent runs on mirror pushes: GitHub reads workflows from the pushed ref.

**Owner setup.** In GitHub Actions, disable `docker.yaml`, `release.yml`,
`release-pypi.yml`, `backend.yaml`, `frontend.yaml` and `issue-label.yaml`.
Set the default branch to `crystalvibe28/main` to expose manual dispatch.
Avoid pushing `main`, `dev` or `v*` tags to origin unless those workflows are disabled.

**Merge notes.** Mirror changes to the default variant's build arguments in upstream `docker.yaml`.
New upstream workflows are active by default in the fork. Disable unwanted ones in GitHub Actions.

### 10. Manual-only context compaction

`feat/context-compaction-manual-only` · `6907ec820` (2026-12-03)
`feat(chat): add manual-only context compaction mode` · merged by `e9a0d6649`.

Upstream's single `chat.context_compaction.enable` switch gates both automatic
compaction and the manual `/compact` command. The owner wants `/compact` without
automatic compaction. A new key `chat.context_compaction.auto` (default `True`,
env `ENABLE_CONTEXT_COMPACTION_AUTO`) adds that mode. No schema change or migration.

- `backend/open_webui/utils/context_compaction.py`: `_load_config` reads `auto`
  (missing means `True`). `split_messages` returns before splitting when it is off,
  after applying the latest summary checkpoint. Every automatic path in
  `middleware.py` uses `split_messages`. `compact_chat_branch` (manual) and
  `apply_summary_checkpoint` still check only `enable`.
- `backend/open_webui/config.py` adds the env constant and the `DEFAULT_CONFIG` entry,
  needed when persistent config is disabled.
- `backend/open_webui/routers/chats.py` maps `ENABLE_CONTEXT_COMPACTION_AUTO`,
  defaults it to `True` in `ChatConfigForm`, and preserves the saved value when an
  older client omits it (the redundant `setdefault` in `get_chat_config_values` was
  removed in `f11b00179` because `Config.get_many()` already returns `DEFAULT_CONFIG` values).
- `src/lib/components/admin/Settings/Features.svelte` (moved from `Interface.svelte`
  in v0.14.0 merge `f11b00179`) registers `ENABLE_CONTEXT_COMPACTION_AUTO` in
  `settingLabels`, adds the switch as the first row under the compaction switch and
  hides the token threshold and cap when it is off. The
  `settings.admin.interface.contextCompactionAuto.*` keys exist in en-US and zh-TW.
- `backend/tests/test_context_compaction_auto.py` covers the gate.

While `auto` is off, per-model or per-user `compact_token_threshold` has no effect.
Upstream ignores the extra config row. After switching back to upstream, automatic
compaction resumes whenever `enable` is on.

**Merge notes.** Re-check that every automatic path still goes through
`split_messages` and that the manual endpoint does not, then check the
`set_chat_config` preserve set and the compaction block in `Features.svelte`.
Patch 3 reads this key through `features.enable_context_compaction_auto` in `main.py`.

## Checks after an upstream merge

- **Do not run local tests or frontend builds on this host.** This roughly 8 GB machine
  cannot handle local test/build load cleanly; rely on CI for builds unless the owner
  adds another environment or explicitly requests local runs.
- Perform lightweight static checks only: verify zero conflict markers (`git diff --check`),
  check JSON validity for edited manifests/locale files, and verify the minimal fork diff
  against the upstream tag (`git diff --cached --stat vX.Y.Z`).
- Only if the owner explicitly requests checks (or on a separate environment):
  - Patch 2 & Patch 10 unit tests via `.venv/bin/python`:
    `PYTHONPATH=backend .venv/bin/python -m unittest discover -s backend/tests -p test_model_context_window.py`
    and `-p test_context_compaction_auto.py` (each creates a temporary `DATA_DIR`).
  - Frontend dependencies & formatting: `npm ci --engine-strict=false` and
    `npx prettier --check` on touched Prettier-supported files.
  - Before committing after any local build, restore generated changes under
    `backend/open_webui/static/` and in `static/pyodide/pyodide-lock.json`.

## Keep this file in sync

As part of each commit task, update and commit this guide without a separate request.
This is the exception to the commit-on-request rule. Record only committed changes.
Update the affected patch record with its summary, reason,
branch, commits, files and merge notes. Include the date and subject for patch
commits and identify their merge commits. Check every recorded hash with
`git log -1 <hash>`. The status table covers pre-reset patches 1–9. Update it when one changes status.
Assign new patches the next free number starting at 10. Never reuse 1–9.

Preserve patch numbers when a change is dropped or superseded and record why.
Update the version after a bump and revisit each active patch after a release.
Commit guide updates separately as `docs(agents): <summary>` on
`crystalvibe28/fix` and merge into `crystalvibe28/main`. One guide commit can
cover the same task's commits. Doc-only commits are not patches and are not listed.
