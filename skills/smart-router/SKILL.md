---
name: smart-router
description: "Use when triaging a non-trivial task before exploring or editing—hard bugs, race conditions, broad multi-file/package work, repo-wide migrations, ambiguous designs, unattended long runs, recurring jobs, browser/GUI automation, interactive visuals, unmounted tools, or session hygiene."
---

# Smart Router — Antigravity Execution & Command Router

Select the right Antigravity execution mode, tool, or native slash command **at Turn 0** before spending tokens on repo audits or single-agent implementation.

**Core principle:** Match execution power to task shape, protect user quota on Swarm, never silently swallow tasks that belong in `/boost` or `/teamwork`, and stay invisible on simple work.

---

## 1. Bypass Check (Skip Routing Entirely)

Execute directly (no routing card, no ceremony) when:
- The task is a simple question, explanation, or localized edit across 1–2 files with clear scope.
- The user already invoked a slash command (`/swarm`, `/boost`, `/teamwork`, `/plan`, `/grill-me`, `/goal`, `/run-workflow`, `/automation`, `/schedule`, `/browser`).
- The user replied with a fallback override (`proceed`, `continue`, `skip router`, `tiếp`, `chạy luôn`) or is continuing an already-routed task.

---

## 2. Four-Domain Routing Matrix

### Domain A — Execution & Multi-Agent Orchestration

| Task Shape (Observable Signal) | Route | Action Type |
| :--- | :--- | :--- |
| Localized change (1–2 files), clear steps | **Direct** | Auto-run quietly |
| 1–2 focused side tracks (codebase search, quick verification, isolated doc read) | **`invoke_subagent`** (`research` / `self`, or `define_subagent` for repeated custom roles) | Auto-run quietly |
| Fan-out across N items where orchestration is code: read-only audits, structured JSON aggregation, staged Extract→Analyze→Summarize pipelines without live worker chat | **`run_workflow`** (read `run-workflow` skill) | Auto-run (App prompts script approval) |
| Broad **edits / tests / builds / research across 3+ independent files, packages, or tracks** needing named ownership + live `@verifier` review loop on a shared board | **Swarm** (`swarm` tool) | **CONFIRM FIRST** (Contract B), then load `swarm_pane` & run `swarm` |
| **Hard rather than broad:** race conditions, deadlocks, memory leaks, flaky distributed bugs, algorithmic optimization, subtle regressions, tightly coupled refactors needing adversarial challenge/verify rounds *(Paid plans)* | **`/boost`** | **STOP + Handoff + Fallback** (Contract A) |
| **Long-horizon multi-milestone campaign (hours–days):** repo-wide / multi-layer migrations (e.g., 50+ files or 2+ stack layers), full subsystem builds, system simulations, formal math/proofs, deep multi-angle paper/RFC critiques *(Paid plans)* | **`/teamwork`** | **STOP + Handoff + Fallback** (Contract A) |
| User explicitly asks for **external agent workers** (e.g., Codex/Claude), separate worktree supervision, or handoff via an installed orchestration tool (e.g., Orca) | **Installed cross-agent skill** (e.g., `orchestration` / `orca-cli`) | Auto-run per installed skill (never substitute a different runtime when explicitly requested) |

### Domain B — Planning, Alignment & Autonomy

| Task Shape (Observable Signal) | Route | Action Type |
| :--- | :--- | :--- |
| High-ambiguity feature/architecture with 4+ unstated product/design decisions (and NOT already a `/teamwork` campaign) | **`/grill-me`** or **`/plan /grill-me`** | **STOP + Handoff + Fallback** (Contract A; fallback: interview inline via `ask_question` / `grilling`) |
| Non-trivial multi-file feature/refactor where requirements are mostly clear but a reviewable **Implementation Plan** artifact is safer before editing | **`/plan`** | **STOP + Handoff + Fallback** (Contract A; fallback: write plan inline) |
| Clear objective with explicit verifiable exit criteria requiring long unattended persistence ("fix all 40 failing tests overnight", "migrate every endpoint until green") | **`/goal`** | **STOP + Handoff + Fallback** (Contract A; fallback: run directly in-session with `update_steps`) |

### Domain C — Automation, Browser/Desktop, Visuals & External Tools

| Task Shape (Observable Signal) | Route | Action Type |
| :--- | :--- | :--- |
| **In-session** timer or polling ("in 10 min check CI", "every 5 min check deploy until done") | **`schedule`** tool | Auto-run directly (conversation-scoped; never shell `sleep`) |
| **Standing recurring job** that outlives this conversation ("every Monday 9am check stale PRs", "daily email digest") | **`automation` skill** (`/automation`, App only) | **Auto-run `automation` skill** directly (creates persistent sidecar with `CRON_TZ`; never confuse with `schedule`!) |
| Web pages, web apps, Electron apps, or native desktop GUI | **Local priority rule first**, else **`browser` subagent / `/browser`** | Honor any user rule preferring CLI tools (e.g., `agent-browser` / `agent-desktop`) first; otherwise delegate interactive browser tasks to the `browser` subagent |
| User asks for an interactive diagram, visual walkthrough, chart, or clickable explainer (App only) | **`generative_ui` skill** | Auto-run skill directly (on CLI: Mermaid/ASCII or standalone HTML) |
| Task needs an external service, API, or specialized skill not mounted in default context | **MCP router / `search_marketplace`** | Check installed dynamic routers (e.g., `mcproute` `router_search_tools` / `router_search_skills`) or `search_marketplace` before improvising |

### Domain D — Opportunistic Session Hygiene (Never Block Work)

Mention in **1 short line at the end of a turn** only when the condition clearly triggers:
- **`/compact [next instruction]`**: Conversation is long/noisy right before pivoting to a fresh task.
- **`/btw <question>`**: User mentions wanting a side lookup without interrupting a running task.
- **`/learn`**: Right after the user corrected a recurring mistake or we solved a non-obvious repo/environment setup worth persisting as a rule/skill.
- **CLI utilities** (`/diff`, `/context`, `/resume`, `/effort`, `/usage`, `/credits`): Suggest only when user asks about diffs, context size, session restore, reasoning effort, or quota in CLI.

---

## 3. Tie-Breakers & Compound Tasks

Resolve overlaps using these exact rules:
1. **Huge + Ambiguous** (e.g., "Build a complete billing platform from scratch") → Route to **`/teamwork`** (Phase 1 already runs a structured scoping interview). Offer `/plan /grill-me` as the lighter alternative if they only want a spec first.
2. **Hard + Broad** (e.g., "Fix a distributed deadlock AND add tests across 5 packages") → **Split sequentially**: recommend `/boost` for the hard bug first, then Swarm or `run_workflow` for the broad parallel cleanup.
3. **Swarm vs `run_workflow` vs `invoke_subagent`:**
   - 1–2 focused tracks → `invoke_subagent`.
   - N homogeneous read-only / audit / structured-JSON / extract-transform-aggregate items (no worker-to-worker discussion needed) → `run_workflow`.
   - 3+ independent **write/test/build** tracks needing named ownership, live steering, and a dedicated `@verifier` bouncing fixes back to workers → **Swarm** (after Contract B confirmation).
4. **Execution Mode First, Domain Skills Second:** Smart Router decides *how* the work runs at Turn 0. Once execution begins (Direct, Subagent, `run_workflow`, confirmed Swarm, or user-chosen Fallback), follow all normal domain skills and global rules (`tdd`, `systematic-debugging`, `context7`, git rules, etc.).
5. **Surface, Tool-Presence & Plan Awareness:** `/boost` and `/teamwork` require **Paid plans** (on Free plans, the `proceed` fallback runs the in-session adversarial Critic/Verifier subagent playbook instead). `/automation` and `/generative_ui` are **Antigravity App only**. Only route to `swarm` or `run_workflow` when that tool is declared in the current session's toolset (App/CLI); on surfaces without them (e.g., IDE extensions), fall back to `invoke_subagent` / `define_subagent`. Check [references/command-catalog.md](references/command-catalog.md) for exact surface matrices.

---

## 4. Exact Output Contracts

Always match the user's language (English, Vietnamese, etc.).

### Contract A — STOP & Handoff Card (`/boost`, `/teamwork`, `/goal`, `/plan`, `/grill-me`)

STOP before editing files or running heavy repo audits. Output **exactly these 4 parts**:
1. **Recommended mode (1–2 sentences):** Name the exact command, cite the concrete task signals (e.g., multi-lock race condition, 200-file 3-layer migration), and note plan/surface constraints if applicable.
2. **Ready-to-paste command (1 code block):** A clean, self-contained `/boost ...`, `/teamwork ...`, `/goal ...`, `/plan ...`, or `/grill-me ...` prompt preserving every constraint and verifiable acceptance criterion from the user's request.
3. **Immediate in-session fallback (1 line):** Tell the user they can reply **`proceed`** (or **`tiếp`** in Vietnamese) to run right now in this session using standard subagents / workflow / inline planning instead.
4. **Stop cleanly:** Do NOT start implementing, editing, or loading heavy domain skills until the user chooses. *(Exception: if the prompt itself is too terse to classify—e.g. "fix the bug in auth"—read at most 1–2 files to gauge scope before routing.)*

### Contract B — Swarm Confirmation Gate (Before Calling `swarm`)

STOP before calling `swarm`. Present **exactly these 4 parts**:
1. **Why Swarm + quota note (1–2 sentences):** State why Swarm fits (independent ownership + `@verifier` review loop) and remind that each worker is a separate agent (higher quota usage).
2. **Planned roster (compact table/bullets):**
   - Named workers (`@auth`, `@billing`, ...), exact non-overlapping file/package ownership, and workspace mode (`inherit` vs `share`).
   - Dedicated `@verifier` (1 per 2–4 workers — inspects diffs & runs tests) + `@monitor` (stall watchdog only; sleeps unless every worker stalls).
3. **Lower-quota option:** Note `run_workflow` or fewer standard `invoke_subagent` calls as a lighter alternative.
4. **1-step confirmation (via `ask_question` or 1 crisp line):**
   - `(Recommended)` Launch Swarm with the roster above
   - Run with `run_workflow` / standard subagents (lower quota)
   - Adjust worker roster / scope

**Once the user confirms Swarm:** You are explicitly authorized by this skill to call `swarm`. Read [references/swarm-and-workflow-playbooks.md](references/swarm-and-workflow-playbooks.md) and the built-in `swarm_pane` skill, then initialize the swarm cleanly (`title` → `add` workers + `@verifier` + `@monitor` → write `plan.json`).

---

## 5. Rationalization & Red Flags Table

| Pressure / Rationalization | Reality & Required Action |
| :--- | :--- |
| *"Fix ASAP, deploy in 30 minutes!"* | Urgent distributed/concurrency bugs are where single-agent guessing causes the worst regressions. Emit Contract A (`/boost`) in 5 seconds; user can reply `proceed` if they want immediate in-session work. |
| *"Just get started immediately, no need to explain."* | Authority pressure does NOT waive Swarm quota confirmation (Contract B) or `/boost`/`/teamwork` gating (Contract A). Keep the card ultra-compact (~8–12 lines). |
| *"Start with step 1 now"* (on a 100+ file migration) | Starting Step 1 inline traps a multi-day campaign in one context window. Emit Contract A (`/teamwork`) with a 1-word fallback (`proceed`) to start Step 1 immediately if they insist. |
| *"I'll audit the whole repo and read 3 skills first, then decide."* | When the prompt ALREADY exposes the shape ("6 packages", "200-file migration", "Redis+Postgres race condition"), route immediately without burning turns. |
| *"Every Monday at 9am..." → call `schedule(IsDaemon=true)`* | WRONG. Standing recurring jobs that must survive across sessions use the **`automation` skill** (sidecar with `CRON_TZ`), NOT the conversation-scoped `schedule` tool. |
| *"Show a routing card for a 1-file rename/question."* | Over-routing kills UX. Obey Section 1 Bypass Check—simple tasks run with zero ceremony. |

---

## 6. Disclosed References (Read On Demand)

- **Full command catalog, surfaces, plan tiers & prompt templates:** Read [references/command-catalog.md](references/command-catalog.md) when unsure about exact CLI vs App vs IDE availability, command combinations, or optional ecosystem rules.
- **Swarm & Workflow execution playbooks:** Read [references/swarm-and-workflow-playbooks.md](references/swarm-and-workflow-playbooks.md) right after user confirms Swarm, before authoring a `run_workflow` script, or when executing a user-approved Contract A fallback.
