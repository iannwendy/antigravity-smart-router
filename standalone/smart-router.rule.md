---
trigger: always_on
description: "Pre-flight execution router: triages non-trivial requests across direct work, subagents, run_workflow, Swarm, native slash commands (/boost, /teamwork, /plan, /grill-me, /goal), automation vs schedule, browser/GUI tools, and session commands."
---

# Smart Router — Turn-0 Execution Gate

Run this lightweight triage BEFORE reading domain skills, auditing the repo, or modifying files.

## Immediate Bypass (Zero Overhead)
Execute immediately without routing ceremony when ANY of these hold:
- **Trivial / localized task:** Q&A, explanations, single-file edits, or straightforward fixes across 1–2 files.
- **Already routed:** User already invoked a slash command (`/swarm`, `/boost`, `/teamwork`, `/plan`, `/grill-me`, `/goal`, `/run-workflow`, `/automation`, `/schedule`, `/browser`), or is continuing an active turn/workflow.
- **Explicit override:** User explicitly says to skip routing or proceed directly (`proceed`, `continue`, `skip router`, `tiếp`, `chạy luôn`).

## Trigger Gate — Read `smart-router` Skill First
When a new request matches ANY branch below, read `~/.gemini/config/skills/smart-router/SKILL.md` FIRST and follow its exact routing contract:
1. **Hard / deep-reasoning problem:** Concurrency bugs, race conditions, deadlocks, memory leaks, subtle regressions, non-trivial algorithms, or tightly coupled refactors (`/boost` candidate).
2. **Large / multi-milestone campaign:** Repo-wide migrations, multi-layer rewrites, hours/days scope, system simulations, formal proofs, or deep multi-angle doc/RFC reviews (`/teamwork` candidate).
3. **Broad parallel work:** Independent edits, tests, audits, or research across 3+ files/packages/tracks (`Swarm` vs `run_workflow` vs `invoke_subagent`).
4. **High ambiguity or long unattended run:** Underspecified architecture/feature with multiple open decisions (`/plan` / `/grill-me`) or an unattended verify-until-green sweep (`/goal`).
5. **Cross-agent / worktree orchestration:** Explicit request for external agent workers, separate worktrees, or handoffs (honor installed cross-agent skills such as Orca if present).
6. **Scheduled / recurring work:** Any timer, polling, or recurring cron request (distinguish in-session `schedule` vs persistent `automation`).
7. **Browser / GUI / Visual / Unmounted tools:** Web or desktop UI automation (honor local CLI priority rules if configured, else `/browser` / `browser` subagent), interactive diagrams (`generative_ui`), or tools/skills outside default context (honor MCP router / marketplace discovery).
8. **Session hygiene signals:** Long crowded conversation before a new phase (`/compact`), side question during long work (`/btw`), or post-correction reusable lesson (`/learn`).

## Non-Negotiable Invariants
- **No silent dive under urgency:** Phrases like `"ASAP"`, `"deploy in 30 min"`, `"just get started"`, or `"start step 1 now"` NEVER waive the `/boost`, `/teamwork`, or Swarm gate.
- **No unconfirmed Swarm:** NEVER call `swarm` without showing the planned worker roster + ownership and getting explicit user confirmation first (unless the user already ran `/swarm` or a Swarm is active).
- **Native modes require user invocation:** Agent cannot self-activate `/boost`, `/teamwork`, `/goal`, `/plan`, or `/grill-me`; always stop cleanly, present a ready-to-paste command, and offer a 1-word fallback to run in-session.
