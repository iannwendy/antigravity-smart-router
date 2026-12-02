# Antigravity Smart Router

> **Turn-0 execution & command router for Google Antigravity (App, CLI, and IDE).**  
> Automatically triages non-trivial requests across **Direct execution**, **Subagents**, **Dynamic Workflows (`run_workflow`)**, **Swarm** (with quota confirmation), native platform modes (**`/boost`**, **`/teamwork`**, **`/plan`**, **`/grill-me`**, **`/goal`**), **Automation vs. Schedule**, and session hygiene (**`/compact`**, **`/btw`**, **`/learn`**)—with zero overhead on simple tasks.

---

## Why Smart Router?

Google Antigravity offers multiple orchestration tiers, but agents face three common failure modes out of the box:

1. **Silent single-agent dive under urgency:** When a prompt says *"Fix this distributed race condition ASAP, we deploy in 30 minutes"* or *"Migrate this 200-file monorepo, start step 1 now"*, agents immediately dive into single-agent execution instead of pointing you to **`/boost`** or **`/teamwork`** (which only the user can invoke natively).
2. **Quota surprises or missed parallelism:** Broad 3+ package work either runs sequentially in one thread or risks burning quota rapidly if Swarm opens without showing the worker roster first.
3. **Tool & command confusion:** Recurring standing jobs (e.g., *"Every Monday at 9 AM check stale PRs"*) get routed to the conversation-scoped `schedule` tool instead of persistent **`/automation`** sidecars (`CRON_TZ`), or simple 1-file edits get bogged down by routing ceremony.

**Smart Router solves this with a 3-layer progressive disclosure architecture:**

```text
Turn 0: rules/AGENTS.md (~3 KB always-on gate)
   ├── Trivial task / already routed / "proceed" ──► Zero-overhead immediate bypass
   └── Matches 1 of 8 trigger branches ──► Loads skills/smart-router/SKILL.md
                                              ├── Auto-runs agent-capable modes (Direct, Subagents, run_workflow, automation, schedule, generative_ui)
                                              ├── Contract B: 1-step quota confirmation before calling `swarm`
                                              ├── Contract A: STOP + ready-to-paste `/boost`, `/teamwork`, `/plan`, `/grill-me`, `/goal` + 1-word fallback (`proceed`)
                                              └── Loads `references/` only when needed (command catalog & playbooks)
```

---

## Routing Overview

| Domain | Task Shape | Route | Behavior |
| :--- | :--- | :--- | :--- |
| **Execution** | Simple Q&A or 1–2 file edit | **Direct** | Immediate bypass (zero routing ceremony) |
| **Execution** | 1–2 focused side tracks / lookups | **`invoke_subagent`** / **`define_subagent`** | Auto-run quietly |
| **Execution** | Homogeneous N-item audits, JSON aggregation, staged pipelines | **`run_workflow`** | Auto-run (App prompts script approval) |
| **Execution** | 3+ independent files/packages needing named writers + `@verifier` | **Swarm (`swarm`)** | **Contract B:** Show worker roster + quota note, wait for 1-click confirmation |
| **Execution** | Hard bugs, race conditions, deadlocks, algorithms, tricky refactors *(Paid)* | **`/boost`** | **Contract A:** STOP + copy-paste command + `proceed` fallback |
| **Execution** | Multi-milestone campaigns (hours–days), repo-wide migrations, proofs *(Paid)* | **`/teamwork`** | **Contract A:** STOP + copy-paste command + `proceed` fallback |
| **Planning** | High-ambiguity design (4+ open decisions) or reviewable plan needed | **`/grill-me`**, **`/plan`**, **`/plan /grill-me`** | **Contract A:** STOP + copy-paste command + inline fallback |
| **Autonomy** | Long unattended verify-until-green sweep | **`/goal`** | **Contract A:** STOP + copy-paste command + fallback |
| **Scheduling** | In-session timer/polling ("in 10 min check CI") | **`schedule`** tool | Auto-run directly (conversation-scoped) |
| **Scheduling** | Standing recurring job ("every Monday 9 AM check PRs") *(App)* | **`automation` skill** | Auto-run directly (persistent sidecar with `CRON_TZ`) |
| **UI / Tools** | Web/desktop GUI, interactive visuals, unmounted tools | Local CLI rule / `/browser`, `generative_ui`, MCP router | Honors user's global rules first, then built-in tools |
| **Session** | Crowded context, quick side check, post-correction lesson | **`/compact`**, **`/btw`**, **`/learn`** | Opportunistic 1-line hint at natural boundaries (never blocks work) |

---

## Installation

Clone the repository and run `scripts/install.sh`.

### Option 1 — Install as an Antigravity Plugin (Recommended)

Installs as a single toggleable bundle in `~/.gemini/config/plugins/smart-router` (manageable from **Customizations → Installed → Smart Router** in Antigravity App):

```bash
git clone https://github.com/iannwendy/antigravity-smart-router.git
cd antigravity-smart-router
bash scripts/install.sh --plugin
```

For live local editing (symlink instead of copy):

```bash
bash scripts/install.sh --plugin --symlink
```

### Option 2 — Install as Standalone Rule + Skill

Installs `standalone/smart-router.rule.md` into `~/.gemini/config/rules/smart-router.md` and `skills/smart-router/` into `~/.gemini/config/skills/smart-router/`:

```bash
bash scripts/install.sh --standalone
```

> **Tip:** Switching between `--plugin` and `--standalone`? Add `--clean-other` so the old mode is removed and the rule isn't loaded twice. Preview any install first with `--dry-run`.

### Uninstall

```bash
bash scripts/install.sh --uninstall
```

---

## Repository Structure

```text
antigravity-smart-router/
├── plugin.json                                     # Antigravity plugin manifest
├── rules/
│   └── AGENTS.md                                   # Always-on Turn-0 gate (plugin mode, no frontmatter)
├── standalone/
│   └── smart-router.rule.md                        # Always-on Turn-0 gate (standalone mode, YAML frontmatter)
├── skills/
│   └── smart-router/
│       ├── SKILL.md                                # Core 4-domain routing contract & anti-rationalization table
│       └── references/
│           ├── command-catalog.md                  # Full App/CLI/IDE command matrix, ecosystem hooks, templates
│           └── swarm-and-workflow-playbooks.md     # Swarm (swarm_pane), run_workflow, subagent & fallback playbooks
├── scripts/
│   ├── install.sh                                  # Plugin / standalone / symlink / dry-run installer
│   └── validate.py                                 # Manifest, frontmatter, link & portability validator
├── LICENSE                                         # MIT
└── README.md
```

---

## Optional Ecosystem Compatibility

Smart Router is portable out of the box and **never overrides your existing global rules** (`~/.gemini/GEMINI.md`, `AGENTS.md`, or installed plugins):

- **Browser / Desktop CLIs:** Honors standing CLI-first preferences (e.g., `agent-browser`, `agent-chrome`, `agent-desktop`) before falling back to `/browser` (`browser` subagent).
- **MCP Routers & Marketplace:** Checks installed dynamic routers (e.g., `mcproute`) or Marketplace before improvising around missing tools.
- **Cross-Agent Orchestrators:** Honors explicit requests for external agent workers (e.g., Orca `orchestration` / `orca-cli`, Codex, Claude) without substituting native subagents.
- **Free vs. Paid Plans & Surfaces:** Checks tool availability across App, CLI, and IDE extensions. If you are on a Free plan (where `/boost` and `/teamwork` aren't enabled) or want to stay in-session, reply **`proceed`** (or **`tiếp`**) to any handoff card to trigger the built-in adversarial Critic/Verifier fallback playbook.

---

## Validation

Run the repository validator (zero external Python dependencies):

```bash
python3 scripts/validate.py
bash -n scripts/install.sh
```

The routing contract was verified with subagent pressure testing (RED baseline vs. GREEN post-skill) across urgency pressure (*"deploy in 30 min"* → `/boost`), impatience pressure (*"just get started immediately"* → Swarm confirmation gate), large-migration pressure (*"start step 1 now"* → `/teamwork`), zero-overhead trivial bypass, `automation` vs. `schedule` separation, read-only `run_workflow` fan-out, and compound tasks.

---

## Hướng dẫn nhanh (Tiếng Việt)

- **Smart Router là gì?** Bộ Rule `always_on` mỏng (~3 KB) + Skill phân luồng ở Turn 0 cho Google Antigravity, giúp agent tự chọn đúng công cụ (`Direct`, `Subagent`, `run_workflow`, `automation`, `schedule`), hỏi xác nhận 1 bước trước khi bật **Swarm** (tránh cháy quota), và dừng lại soạn sẵn lệnh **`/boost`**, **`/teamwork`**, **`/plan`**, **`/grill-me`**, **`/goal`** khi gặp bài toán cần chế độ native.
- **Không làm phiền việc nhỏ:** Câu hỏi nhanh hoặc sửa gọn 1–2 file được bỏ qua hoàn toàn (0 bước trung gian).
- **Cài nhanh (Plugin):**
  ```bash
  git clone https://github.com/iannwendy/antigravity-smart-router.git
  cd antigravity-smart-router
  bash scripts/install.sh --plugin
  ```
- **Bỏ qua thẻ đề xuất bất cứ lúc nào:** Chỉ cần nhắn **`tiếp`** (hoặc **`chạy luôn`** / **`proceed`**) để chạy thẳng trong phiên hiện tại bằng subagent/workflow thường.

---

## License

[MIT](LICENSE)
