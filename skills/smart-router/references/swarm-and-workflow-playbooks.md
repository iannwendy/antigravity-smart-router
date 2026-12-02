# Swarm, Workflow & Subagent Execution Playbooks

Operational playbooks for `smart-router` once the execution mode is selected or confirmed.

---

## 1. Confirmed Swarm Playbook (`swarm` tool)

Run this checklist **only after** the user confirms Contract B (or explicitly ran `/swarm`):

### Step 1 — Load `swarm_pane` First
Read the built-in `swarm_pane` skill (`~/.gemini/antigravity/builtin/skills/swarm_pane/SKILL.md`) so the Swarm UI Overview renders cleanly.

### Step 2 — Title & Slice Non-Overlapping Ownership
1. Call `swarm(action="title", title="<short 3-6 word title>")`.
2. Partition work so **no two writers own the same file**:
   - Prefer slicing by package, directory, route group, or independent test suite.
   - Name workers semantically: lowercase `a-z0-9-_` (max 24 chars), e.g., `auth`, `billing`, `email`, `docs` (or use `tasks=[...]` with a short base name like `pkg` → `pkg-1..pkg-N` for homogeneous slices).
3. Choose **workspace mode** carefully:
   - `workspace="inherit"`: Read-only researchers, verifiers, monitors, OR writers touching strictly disjoint files with no concurrent build/lockfile collisions.
   - `workspace="share"`: Writers editing or building concurrently where separate working copies prevent git/build interference (land/merge each worker's changes BEFORE calling `swarm(action="kill")`, because `kill` permanently deletes its working copy!).
   - `workspace="branch"`: Isolated full clone when complete repository isolation is required.

### Step 3 — Always Pair Writers with `@verifier` and `@monitor`
- Add **1 `@verifier`** (`workspace="inherit"`) per **2–4 writer workers**. Brief it to inspect diffs, run real test/build commands, and `@mention` the owning worker directly on the board for fixes until clean.
- Add **`@monitor`** (referencing the built-in `swarm_monitor` skill in its brief) so stalled swarms self-unstick without polling.
- Do **not** add a separate narrator (the Swarm UI Overview replaces it).

### Step 4 — Write Public, Self-Contained Briefs
Every worker starts with an empty context. Each `brief` must state:
1. **Owned scope** (exact paths/packages it owns).
2. **Do-not-touch boundary** (files owned by other workers).
3. **Definition of done** (exact commands/tests to run and what to report on the board, e.g., `@verifier`).
4. For visual/UI changes, include the `swarm_pane` screenshot line convention.

### Step 5 — Write `plan.json` & Stay Coordinator-Only
- Immediately after adding workers, write `<appData>/brain/<conversation-id>/.system_generated/swarm/plan.json` per `swarm_pane`.
- **Coordinator stays hands-off:** Do not do technical implementation yourself; coordinate, adjudicate blockers, switch models if a worker hits quota (`swarm(action="model", ...)` — never `kill` and re-`add`), land changes from `share`/`branch` workspaces, and report verified completion to the user.
- Call `swarm(action="kill", ...)` only when work is landed and over (never as a pause; idle workers sleep for free at zero token cost).

---

## 2. Dynamic Workflow Playbook (`run_workflow`)

Prefer `run_workflow` over Swarm when:
- Work is a programmatic loop over **N items** (e.g., review 12 changed files, audit 20 endpoints, triage 30 bugs).
- You need **typed JSON outputs** (`schema={...}`) aggregated in Python.
- Agents do **not** need live multi-turn discussion with each other on a shared board.
- You want a lighter-model fan-out (`model="flash"` or `"flash_lite"`) for read-only analysis + a stronger final aggregator.

**Execution rules:**
1. Read the built-in `run-workflow` skill (`~/.gemini/antigravity/builtin/skills/run-workflow/SKILL.md`) before authoring the script.
2. Save non-trivial scripts to `<artifact-dir>/scratch/<name>.py` and invoke via `ScriptPath` so edits/reruns are clean.
3. Always use `phase("...")`, meaningful `role=...`, explicit `schema=...`, and `workspace="branch"` or `"share"` whenever parallel agents write files.
4. Keep in mind: if one agent in `parallel()` fails, sibling agents cancel; guard against flaky sub-tasks or partition batches cleanly.

---

## 3. Standard Subagent Playbook (`invoke_subagent`)

Prefer `invoke_subagent` over both Swarm and `run_workflow` when:
- You have **1–2 focused side tasks** (e.g., codebase exploration via `research`, isolated spike/implementation via `self` with `Workspace="share"`).
- You need a reusable custom role 2+ times inside this session without Swarm overhead → define it once via `define_subagent` (or create a persistent agent in `~/.gemini/config/agents/<name>.md`) and call `invoke_subagent`.
- No live shared board or Python orchestration script is needed.
- **Cost & speed hygiene:** Use `Model="flash"` for simple bounded lookups if appropriate (default `"inherit"` for complex code reasoning). Never poll subagents in a loop—wait for reactive wakeup notifications.

---

## 4. Fallback Execution When User Declines `/boost` or `/teamwork`

If the user replies **`proceed` / `tiếp`** to a Contract A card (or is on a Free plan):
- **`/boost` fallback (deep reasoning in-session):**
  1. Follow evidence-first root-cause debugging before writing fixes.
  2. Dispatch 1–2 parallel `research` subagents to trace independent call paths / hypotheses with concrete evidence.
  3. After drafting a fix, dispatch an independent `self` subagent acting as **Adversarial Critic/Verifier** (fresh context, no sunk-cost bias) to try to break the fix with edge cases and run real verification commands before declaring done.
- **`/teamwork` fallback (large campaign in-session):**
  1. Do **NOT** big-bang edit. Scope and execute **Milestone 0 / Step 1 only** (architecture audit + baseline regression harness + written milestone plan).
  2. Keep commits atomic and suggest `/compact` between milestones to prevent context rot.
- **`/goal` fallback:** Use `update_steps` with explicit verifiable completion criteria and run full verification commands before finishing.
