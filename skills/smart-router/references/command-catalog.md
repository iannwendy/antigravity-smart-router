# Antigravity Command & Ecosystem Catalog

Reference for `smart-router`. Consult on demand when checking exact surface availability, plan tiers, prompt templates, or optional ecosystem rules.

---

## 1. Native Slash Commands — Complete Reference

### A. Multi-Agent & Delegation

| Command | Can Agent Self-Run? | Surface Availability | Plan Tier | When to Route |
| :--- | :--- | :--- | :--- | :--- |
| **`/boost <task>`** | **No** (Contract A) | App, CLI, IDE ext (VS Code, VS, Eclipse), IDE | **Paid** | Hard bugs, race conditions, deadlocks, memory leaks, subtle regressions, non-trivial algorithms, tightly coupled refactors needing adversarial challenge + re-verification (`DeepCoder` / `DeepInvestigator`). |
| **`/teamwork <goal>`** | **No** (Contract A) | App, CLI, IDE ext (VS Code, VS, Eclipse), IDE | **Paid** | Multi-milestone projects (hours–days), repo-wide migrations, system simulations, formal math/proofs, deep multi-angle doc/RFC reviews. Includes Phase 1 scoping interview, isolated `~/teamwork_projects/<name>` workspace, and `Critic`/`Challenger`/`Auditor`/`Success Auditor` gates. |
| **`/swarm <task>`** | **Via `swarm` tool AFTER Contract B confirmation** | App, CLI | **All** *(org admin toggle on Business/Enterprise)* | Broad tasks splitting cleanly across 3+ independent files, packages, test suites, or tracks with named workers, shared message board, and dedicated `@verifier`. Preview; consumes quota quickly. CLI board: `/swarm board` or `Alt+S`. |
| **`/run-workflow <task>`** | **Yes** (`run_workflow` tool + `run-workflow` skill; App asks script approval) | App, CLI | **All** | Programmatic fan-out/aggregate, loops over N files/PRs/modules, structured JSON schemas, staged `phase` / `parallel` / `pipeline` runs without needing live worker-to-worker board chat. |
| **`/goal <objective>`** | **No** (Contract A) | App, CLI, IDE ext (VS Code, VS, Eclipse), IDE | **All** | Long unattended run with explicit verifiable exit criteria (e.g., fix all failing tests overnight); blocks premature stops until evidence maps to every deliverable. |

### B. Planning & Alignment

| Command | Can Agent Self-Run? | Surface Availability | When to Route |
| :--- | :--- | :--- | :--- |
| **`/plan <task>`** | **No** (Contract A; fallback: inline plan) | App, CLI, IDE ext (all editors), IDE | Multi-file feature or refactor needing read-only exploration + reviewable Implementation Plan artifact before edits. |
| **`/grill-me <task>`** | **No** (Contract A; fallback: `ask_question` / `grilling`) | App, CLI, IDE ext (VS Code, VS, Eclipse), IDE | Underspecified feature/design with 4+ open architectural/product decisions; interviews one question at a time with recommended answers. |
| **`/plan /grill-me <task>`** | **No** (Contract A) | App, CLI, IDE ext, IDE | Combine upfront decision interview + reviewable Implementation Plan before touching code. |

### C. Scheduling, Automation, Browser & Visuals

| Command / Tool | Can Agent Self-Run? | Surface Availability | When to Route |
| :--- | :--- | :--- | :--- |
| **`/schedule <when> <task>`** | **Yes** (`schedule` tool) | App, CLI, IDE ext, IDE | **Conversation-scoped** one-shot timer or recurring wake-up inside the current session (e.g., check CI in 10 min, poll staging every 5 min). Never use shell `sleep`. |
| **`/automation <task>`** | **Yes** (`automation` built-in skill) | **App only** | **Persistent standing background job** (`sidecar.json` with `CRON_TZ=<IANA>`) managed in the Automations tab; starts a fresh conversation per run and survives closing this chat. *(On CLI: explain persistent cron/sidecar option since `/automation` UI is App-only.)* |
| **`/generative_ui <prompt>`** | **Yes** (`generative_ui` built-in skill) | **App only** | Interactive HTML widgets, diagrams, charts, or clickable walkthroughs inline or in the side panel. *(On CLI: use Mermaid/ASCII or standalone HTML.)* |
| **`/browser <task>`** | **Yes** (`browser` subagent — check Section 2 first!) | App, CLI, IDE ext, IDE | Built-in Antigravity `browser` subagent for visual/interactive web workflows. Honor any user global rule that prioritizes external browser CLIs first. |

### D. Session Management, Knowledge & CLI Utilities

| Command | Can Agent Self-Run? | Surface Availability | When to Suggest (Opportunistic Only) |
| :--- | :--- | :--- | :--- |
| **`/compact [next task]`** | **No** | App, CLI | Long/noisy conversation before starting a new phase; preserves key decisions, paths, artifacts, and live subagents. |
| **`/btw <question>`** | **No** | App, CLI, IDE ext, IDE | Quick read-only side question without interrupting an active run or polluting main conversation history. |
| **`/learn [focus]`** | **No** | App, CLI, IDE ext, IDE | Right after user corrects a repeated mistake or we solve a tricky repo/toolchain setup worth saving as a rule or skill. |
| **`/diff`** | **No** | CLI | Inspect workspace diffs, commits, and agent turns interactively. |
| **`/context`** | **No** | CLI | Check context window usage. |
| **`/resume`** | **No** | CLI | Reopen a previous CLI session. |
| **`/agents`** | **No** | CLI | Switch custom agents or monitor background subagents (`Alt+J`). |
| **`/effort`** | **No** | CLI | Tune model reasoning depth (speed vs depth). |
| **`/usage`**, **`/credits`** | **No** | CLI *(+ select IDE ext)* | Check quota usage or AI credit balance. |
| **`/codesearch`**, **`/voice`** | **No** | CLI | Fast workspace search or voice/dictation mode in CLI. |
| **`/plugin`**, **`/agy-customizations`** | **No** (skills readable) | App, CLI, IDE ext, IDE | Manage Marketplace plugins or author rules/skills/hooks/MCPs. |

---

## 2. Optional Ecosystem & User-Rule Integration

Smart Router never overrides a user's standing global rules (`~/.gemini/GEMINI.md`, `AGENTS.md`, or installed plugins). When any of the following tools/plugins are configured in the user's environment, honor them automatically:

1. **Browser & Desktop CLI Priority (optional):**
   - If the user's rules configure CLI-first tools (such as `agent-browser`, `agent-chrome`, or `agent-desktop`), route web/Electron/desktop UI tasks to those CLIs first and treat Antigravity's `/browser` (`browser` subagent) or Playwright MCP as fallback.
   - Otherwise, delegate interactive browser tasks directly to Antigravity's built-in `browser` subagent (or suggest `/browser`).
2. **Dynamic MCP & Skill Routers (optional):**
   - If an MCP router plugin (such as `mcproute`) is mounted, call `router_search_tools` / `router_search_skills` when a task needs unmounted external integrations, and sleep heavy servers after use.
   - Otherwise, check `search_marketplace` before improvising a fragile workaround for an unsupported product/service.
3. **Cross-Agent & Worktree Orchestrators (optional):**
   - If the user has a cross-agent orchestrator installed (such as Orca `orchestration` / `orca-cli`) and explicitly asks for Orca workers, worktrees, handoff, or another named agent (e.g., Codex or Claude), route directly to that skill instead of substituting `invoke_subagent` or Swarm.
4. **Live Documentation MCPs (optional):**
   - If a documentation MCP (such as Context7) is mounted, fetch current library/framework/SDK docs after Turn-0 routing selects execution mode and before writing code.

---

## 3. Ready-to-Paste Prompt Templates (For Contract A)

Adapt to the user's language and plug in concrete paths, symptoms, and verifiable acceptance criteria.

### `/boost` Template
```text
/boost <concise problem statement with exact symptom, affected subsystems/files, and constraints>. Diagnose the root cause with concrete evidence, implement the minimal safe fix, add a regression/stress test that reproduces the failure before the fix and passes after, and verify the full relevant test suite passes.
```

### `/teamwork` Template
```text
/teamwork <high-level campaign goal & scope>. Key requirements: (1) <constraint/compatibility/zero-downtime requirement>, (2) <functional & performance targets>, (3) <objective verification: integration tests, benchmarks, parity checks>. Preserve existing behavior where not explicitly changed.
```

### `/goal` Template
```text
/goal <clear objective>. Do not stop until every item is complete and verified with real command output: <exact verification commands and pass criteria>.
```

### `/plan /grill-me` Template
```text
/plan /grill-me <feature or architecture goal>. Clarify open design trade-offs first, then produce a reviewable implementation plan with file scope, edge cases, and verification steps before editing any code.
```
