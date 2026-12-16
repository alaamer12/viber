# Viber Modes — Pure vs. CLI

Viber v2 separates **knowledge discipline** (always valuable, zero tooling friction) from **CLI census tracking**
(valuable for multi-project automation and formal telemetry, but costly when agents drop bookkeeping).

Choosing between modes is a **Two-Way Door**: a project can start in `pure` and upgrade to `cli` at any time
without moving a single document, or drop from `cli` to `pure` by editing one line in `AGENTS.md`.

---

## 1. Comparison

| Capability | `pure` (Default) | `cli` (Opt-In) |
|---|---|---|
| **Required skills** | `viber` only (plus whatever domain/specialist skills the task needs) | `viber` + `viber` CLI binary |
| **Activation marker** | `## Viber` in `AGENTS.md` (`Mode: pure` or omitted) | `## Viber` in `AGENTS.md` with explicit `Mode: cli` |
| **CLI bookkeeping (`viber use` / `outcome`)** | **Off.** Never run or simulate CLI commands. | **On.** Run `situation`, `next`, `use`, `outcome`, `lint`. |
| **`.viber/.data/` (`viber.json`, `telemetry.db`)** | Not created / not required. | Managed exclusively by the `viber` CLI. |
| **Agent Session Continuity (`.viber/session/`)** | **On.** `HANDOFF.md` + `ACTIVE.md`. | **On.** `HANDOFF.md` + `ACTIVE.md`. |
| **Thin Pointer Ledger (`memory/settled/learnt.md`)** | **On.** | **On.** |
| **Unified Spec Grammar & Graduation Rule** | **On.** | **On.** |
| **Docs Topology (`project-driven` / `feature-driven`)** | **On.** | **On.** |
| **Bundled Node validators (`check_orphans.mjs`, `check_specs.mjs`)** | **On** (optional local/CI run, zero deps). | **On** (alongside `viber lint`). |
| **Sibling utilities (`vcompact`, `vflow`, `vfresh`)** | Optional on-demand only. | Optional on-demand only. |

---

## 2. Canonical `AGENTS.md` Declaration

### Pure Mode (Recommended Default)

```markdown
## Viber
- Mode: pure
- Topology: project-driven   # or: feature-driven
- Docs root: docs/           # or: .viber/docs/
- Session handoff: .viber/session/HANDOFF.md
- Ledger: .viber/memory.md · .viber/settled.md · .viber/learnt.md
- Active specialist lenses: pages, analysis, testing
```

### CLI Mode (Opt-In)

```markdown
## Viber
- Mode: cli
- Topology: project-driven   # or: feature-driven
- Docs root: .viber/docs/
- Census: .viber/.data/viber.json
- Session handoff: .viber/session/HANDOFF.md
- Ledger: .viber/memory.md · .viber/settled.md · .viber/learnt.md
- Active specialist lenses: pages, analysis, testing
```

---

## 3. Why `pure` Is the Default

Empirical usage on large real-world projects (e.g., Kabrha) showed three recurring failure modes when CLI tracking
was mandatory:

1. **Weaker models ignore the CLI** entirely regardless of prompt emphasis, causing spec/behavior drift.
2. **Stronger models under-report**: using 5 skills in a task while recording only 1, forgetting `viber outcome`,
   leaving `notes` empty, and letting `projectPhase` go stale (`DR` while actively shipping production code).
3. **Cognitive budget theft**: spending agent attention on census accounting steals attention from engineering
   correctness and documentation depth.

Making `pure` the default preserves 100% of Viber's real structural value (umbrella ownership, Spec Grammar,
Graduation Rule, topology discipline, session continuity) with zero accounting drag.

---

## 4. Switching Modes (Two-Way Door)

- **Upgrade `pure` → `cli`:** Change `Mode: pure` to `Mode: cli` in `AGENTS.md`, run `viber init` to seed
  `.viber/.data/viber.json`, and confirm the launcher works. Zero documentation files move.
- **Downgrade `cli` → `pure`:** Change `Mode: cli` to `Mode: pure` in `AGENTS.md`. Leave `.viber/.data/` archived
  or remove it if unused. Zero documentation files move.
- **Fallback during a broken CLI session:** If `Mode: cli` is set but the binary fails to execute, report the
  exact error once and continue under `pure` discipline for the remainder of the task. Never fabricate JSON edits.
