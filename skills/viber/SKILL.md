---
name: viber
version: 2.0.0
state: stable
specialized: none
description: 'The Viber v2 regime — disciplined vibe-engineering with two modes: Pure (default, zero-CLI umbrella) and CLI (opt-in live census/telemetry). Organizes project knowledge under a single umbrella using Ownership + the Graduation Rule, a unified Specialist Lens Spec Grammar (Abstraction-Concrete, _context.md basis, state/uses frontmatter, derived index.md), selectable docs topology (project-driven or feature-driven with _shared/ promotion), outcome-driven flexible workflows (sequential 100% or batched ~90%), and cleanly separated Agent Session Continuity (.viber/session/) vs thin-pointer project ledgers (.viber/memory.md, settled.md, learnt.md). Optional sibling utilities (vinit, vcompact, vflow, vfresh, adapt) assist on demand and are never mandatory ceremony.'
when_to_use: Any work inside a project whose AGENTS.md declares Viber — organizing documentation, applying the Specialist Lens Spec Grammar, separating agent session handoff from project specs, enforcing the Graduation Rule between steering-tech and specialist lenses (pages, analysis, testing, etc.), or on /viber and "vibe-engineering with discipline" requests.
argument-hint: "[the work under viber, or status to check where the project stands]"
---

# Viber v2 — The Umbrella, Not a Cage

Viber organizes project knowledge around your code without controlling the code or forcing mechanical bookkeeping.
This file is the standing posture; detailed specs live in `references/` and load **one at a time**.

---

## 1. Activation & Mode Check (First Act)

Read `AGENTS.md`. Viber is active when it carries a Viber declaration (`## Viber` section or any clear sentence
like `"This project uses Viber"` or `"Vibe Mode On"`). No declaration → Viber is off; work normally, and mention
once that `/vinit` sets up the regime. Never add or remove the declaration silently.

Read two project-level declarations from `## Viber` (with safe defaults if omitted):

| Setting | Values | Default | Meaning |
|---|---|---|---|
| **Mode** | `pure` \| `cli` | **`pure`** | `pure`: skill + `.viber/` umbrella only (zero CLI required). `cli`: opt-in `viber` CLI census & telemetry loop. |
| **Topology** | `project-driven` \| `feature-driven` | **`project-driven`** | `project-driven`: `docs/<lens>/<area>/<item>.md`. `feature-driven`: `docs/features/<feature>/<lens>/<item>.md` + `docs/_shared/<lens>/`. |

---

## 2. Operating Loop by Mode

### Mode A: Viber Pure (Default — Zero CLI)

Use when `Mode: pure` (or unspecified). **Do not** run `viber use`, `viber outcome`, `viber situation`, or invent
JSON census files.

1. **Orient:** Read `.viber/session/HANDOFF.md` and `.viber/session/ACTIVE.md` (if present) + `docs/index.md`.
2. **Pull only the context your task needs:** Enter the owning Specialist Lens folder (`pages/`, `analysis/`,
   `testing/`, etc.) or Backbone doc (`steering-perception/`, `steering-topology/`, `steering-tech/`). Ignore unrelated lenses.
3. **Do the real work** with the fitting specialized skill. Steps are **outcome-driven**, not a rigid linear
   checklist: walk step-by-step when maximum rigor (100%) is needed, or merge/batch compatible steps (~90% velocity)
   when the domain is familiar and the user prefers speed.
4. **Update owners & handoff:** Update the owning spec (and its frontmatter `state` / `uses`), run bundled checks
   (`check_orphans.mjs`, `check_specs.mjs`) when docs changed, and refresh `.viber/session/HANDOFF.md` before stopping.

### Mode B: Viber CLI (Opt-In)

Use **only** when `AGENTS.md` explicitly declares `Mode: cli` and the `viber` binary is available.

- Run `viber situation -f json` on entry/resume and `viber next -f json` when choosing next steps.
- Record real invocations with `viber use <name>` (or batched `viber use a b c`) and close them with
  `viber outcome <name> <ok|fail|skip> "<evidence>"`. Never leave unclosed invocations or fabricate state.
- Use `viber lint` to verify census/docs, `viber note --on <name> "…"` for card markers, and `viber now` /
  `viber --project <id>` for multi-project switching.
- **Graceful degradation:** If the CLI is missing or fails, report the exact failure once and continue working
  with **Pure mode** discipline rather than stalling or fabricating JSON census edits.

Details on both modes and switching between them: `references/modes.md`.

---

## 3. Core Architecture — Three Layers, Zero Dual Ownership

Viber governs **where knowledge lives** through three cleanly separated layers:

1. **Umbrella (Viber):** Root map (`docs/index.md`), Topology Mode (`project-driven` vs `feature-driven`),
   Unified Spec Grammar (`references/spec-grammar.md`), and Agent Session Continuity (`.viber/session/`).
2. **Thin Backbone (Split Steering):**
   - `steering-perception`: Product, domain concepts, business policies, user tiers.
   - `steering-topology`: Repository/module boundaries, architectural tiers, dependency contracts (derived from `topology`).
   - `steering-tech` *(thin)*: Tech stack, runtime doctrine, environment/build/deploy playbooks **only** — no
     folder-tree dumps (owned by `steering-topology`) and no deep domain specs owned by Specialist Lenses.
3. **Specialist Lenses (`pages`, `analysis`, `testing`, + any future lens):**
   Deep, professional documentation trees authored by domain-specific skills (`pages/`, `analysis/`, `testing/`,
   and future lenses like `pipelines/`, `workflows/`, `permissions/`, `api/`). Every lens obeys the same
   **Unified Spec Grammar** so agents load narrow, high-signal context and tools can compute cross-lens blast radius.

### The Graduation Rule (Prevents Bloat & Silent Drift)

> A technical topic lives in `steering-tech` as a brief principle **only** while no Specialist Lens owns it.
> The moment a project adopts a Specialist Lens for that domain (e.g., `analysis/`, `testing/`, `pages/`),
> the topic **graduates** out of `steering-tech` completely, leaving a single one-line pointer link behind.

---

## 4. Two-Layer Memory (Never Mix Session Notes with Project Specs)

A common failure is turning `.viber/memory.md` and `.viber/settled.md` into a 90 KB project specification dump
while the next agent session has nowhere to read operational handoff state. Viber v2 separates them strictly:

| Layer | Location | Owned Purpose | Size / Lifecycle Rule |
|---|---|---|---|
| **Agent Session Continuity** | `.viber/session/HANDOFF.md` & `.viber/session/ACTIVE.md` | **Strictly for the next agent session:** active task, exact next action, files in flight, runtime traps/gotchas, current blockers. | Short (<100 lines). Overwritten/pruned on every handoff. Never holds product specs. |
| **Project Conversational Ledger** | `.viber/memory.md`, `.viber/settled.md`, `.viber/learnt.md` | Open/deferred questions (`memory.md`), **1-line pointer** to settled answers (`settled.md`), durable user/project constraints (`learnt.md`). | **Pointer, never copy.** Once a settled answer is propagated to its owning spec, keep only a 1-line summary + link. If `settled.md` exceeds ~80 rows or 25 KB, archive via optional `/vcompact`. |

Full rules and templates: `references/memory.md` and `assets/templates/`.

---

## 5. Standing Behaviors

- **Ownership first, then umbrella:** Domain content stays in its owning Backbone or Specialist Lens directory.
  Only **ownerless** relocatable knowledge lands directly under `.viber/`. Layout homes beat the umbrella:
  generated outputs → `artifacts/<producer>/`, temporary scratch → `scratch/<task>/`, utilities → `tools/`,
  operations → `scripts/`. Root-files (`AGENTS.md`, `README.md`) and production code stay untouched.
- **Epistemic honesty:** Never silently fill an unknown with a plausible default. Mark gaps as `pending` / `open decision`
  and label every discovered fact's basis (`observed | probed | stated | not found`).
- **Draft posture (`[DR]`):** During Draft, specs and settled answers remain revisable (`thaw`). Formal ADRs
  and strict change control begin at Implementation (`[IP]`).
- **Blast-radius awareness:** Before editing any shared primitive (`_<primitive>/`), check incoming `uses:`
  references across lenses (via `check_specs.mjs --blast-radius <path>` or `manager.py`) so silent regressions
  never ship unnoticed.

---

## 6. Load Exactly One Reference

| Question | Read |
|---|---|
| Pure vs CLI mode, activation markers, switching modes | `references/modes.md` |
| Specialist Lens Spec Grammar, `state`/`uses`/`basis` frontmatter, Graduation Rule, `project-driven` vs `feature-driven` | `references/spec-grammar.md` |
| Ownership, participation, umbrella rerouting rules | `references/supervision.md` |
| Canonical project layout, `.viber/session/`, git treatment | `references/structure.md` |
| Two-layer memory rules, templates, compaction tripwires | `references/memory.md` |
| Outcome-driven phases (`[DR][IP][PP]`), sequential vs batched flexibility, split steering | `references/lifecycle.md` |
| Passive Pure Router vs CLI-assisted Router | `references/router.md` |
| CLI config keys, telemetry, multi-project (`cli` mode only) | `references/config.md` |
| Empty templates for session handoff & memory ledgers | `assets/templates/session-handoff.md`, `session-active.md`, `memory.md`, `settled.md`, `learnt.md` |
| Flow diagrams | `assets/diagrams/{supervision-flow,memory-flow,lifecycle-flow,router-fit}.mmd` |

---

## 7. Optional Sibling Utilities (On-Demand, Never Mandatory Ceremony)

These slash-invoked skills are **optional helpers** — invoke only when a concrete trigger fires or the user asks.
Do not run them as ritual overhead.

| Utility | Trigger / Purpose |
|---|---|
| `/vinit` | Bootstrap Viber in a project: pick `pure`/`cli` mode & `project-driven`/`feature-driven` topology, seed `.viber/session/` + ledgers, write `## Viber` in `AGENTS.md`. |
| `/vcompact` | *Optional.* Archive cold history to `.viber/.compact/<id>/` when `settled.md` exceeds ~80 rows / 25 KB or a phase closes. |
| `/vflow` | *Optional.* Capture a genuinely recurring multi-step workflow into `.viber/flow/<name>/` (only after doing it manually 2+ times). |
| `/vfresh` | *Optional.* Audit living docs, verify `state` frontmatter and `uses:` links against current code, refresh stale living docs. |
| `/adapt` | *Optional.* Extend a project's Viber setup with a new Specialist Lens or project-specific skill when existing skills leave a proven gap. |

---

## 8. Bundled Verification Scripts (Zero Dependencies, Works in Pure & CLI)

| Script | Does | Usage |
|---|---|---|
| `scripts/check_orphans.mjs` | Verifies every `.md` in a docs tree has ≥1 incoming link and no broken markdown links. | `node scripts/check_orphans.mjs <docs-root> [--ignore <rel-path>]...` |
| `scripts/check_specs.mjs` | Validates Specialist Lens YAML frontmatter (`state`, `uses`, `basis`), checks cross-lens `uses:` targets, flags unused `_` primitives, and computes reverse blast radius. | `node scripts/check_specs.mjs <docs-root> [--blast-radius <rel-path>] [--strict]` |

---

## 9. What Viber Is Not

Not a rigid linear checklist, not a mandatory CLI accounting burden, not a tech-stack chooser, and not a
replacement for specialized engineering skills (`steering-*`, `pages`, `analysis`, `testing`, `implement`, etc.).
