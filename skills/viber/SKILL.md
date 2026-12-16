---
name: viber
version: 2.0.0
state: stable
specialized: none
description: 'Pure single-skill Viber v2 umbrella: zero-CLI project knowledge organization with a Three-Layer architecture (Umbrella + Thin Split Backbone steering-perception/steering-topology/thin steering-tech + extensible Specialist Lenses), Graduation Rule, Unified Spec Grammar (_context.md basis, _{primitive}/ owners, state/uses frontmatter, derived index.md), selectable docs topology (project-driven or feature-driven with _shared/ promotion), outcome-driven workflows (sequential 100% or batched ~90%), and strict Two-Layer Memory (.viber/session/ continuity vs thin pointer ledgers). Includes self-contained init bootstrap and zero-dependency check_specs.mjs / check_orphans.mjs validators.'
when_to_use: Any work inside a project whose AGENTS.md declares Viber — bootstrapping Viber (/viber init), organizing docs, applying the Specialist Lens Spec Grammar, separating session handoff from project specs, enforcing the Graduation Rule, or on /viber requests.
argument-hint: "[init | status | the work under viber]"
---

# Viber v2 — The Pure Umbrella

Viber organizes project knowledge around your code without controlling the code or imposing CLI accounting.
This file is the standing posture; detailed specs live in `references/` and load **one at a time**.

---

## 1. Activation & Project Settings (`AGENTS.md`)

Read root `AGENTS.md`. Viber is active when it has a `## Viber` section (or clear statement like `"This project uses Viber"`).
No declaration → Viber is off; work normally, and mention once that `/viber init` sets up the regime. Never add or remove it silently.

Read settings from `## Viber` (with safe defaults):

| Setting | Values | Default | Meaning |
|---|---|---|---|
| **Topology** | `project-driven` \| `feature-driven` | **`project-driven`** | `project-driven`: `docs/{lens}/{area}/{item}.md`. `feature-driven`: `docs/features/{feature}/{lens}/{item}.md` + `docs/_shared/{lens}/`. |
| **Docs root** | `docs/` \| `.viber/docs/` | **`docs/`** | Root directory holding backbone & specialist lens specs. |
| **Active specialist lenses** | comma-separated list | *(none yet)* | Adopted lenses (e.g., `pages`, `analysis`, `testing`, ...). |

---

## 2. Bootstrap (`/viber init`)

Safe to re-run at any time; **never overwrites** existing `.viber/session/` or ledger files:

1. **Ask once (with defaults) if unset:** Topology (`project-driven` default | `feature-driven`) and Docs root (`docs/` default | `.viber/docs/`).
2. **Seed `.viber/` from `assets/templates/` if absent:**
   - `.viber/session/HANDOFF.md` (`assets/templates/session-handoff.md`) and `.viber/session/ACTIVE.md` (`assets/templates/session-active.md`)
   - `.viber/memory.md` (`assets/templates/memory.md`), `.viber/settled.md` (`assets/templates/settled.md`), `.viber/learnt.md` (`assets/templates/learnt.md`)
3. **Ensure `.gitignore` rules:** Ignore `artifacts/`, `scratch/`, `**/.venv/`, and stack build outputs; **never** blanket-ignore `.viber/`.
4. **Write `## Viber` into `AGENTS.md` (preserving all other sections):**

```markdown
## Viber
- Topology: project-driven         # project-driven | feature-driven
- Docs root: docs/                 # docs/ | .viber/docs/
- Session handoff: .viber/session/HANDOFF.md
- Ledger: .viber/memory.md · .viber/settled.md · .viber/learnt.md
- Active specialist lenses:        # add as adopted: pages, analysis, testing, ...
```

---

## 3. Daily Operating Loop (Zero-CLI)

1. **Orient (<15s):** Read `.viber/session/HANDOFF.md` (+ `ACTIVE.md` if present) and `<docs-root>/index.md`.
2. **Pull only the needed context:** Enter only the owning Specialist Lens (`pages/`, `analysis/`, `testing/`, etc.) or Backbone folder (`steering-perception/`, `steering-topology/`, `steering-tech/`). Ignore unrelated lenses.
3. **Execute outcome-driven work:** Walk step-by-step (100% rigor) on novel/risky systems, or batch compatible steps (~90% velocity) when speed fits.
4. **Update owners & handoff:** Update spec frontmatter (`state`, `uses`), run `scripts/check_specs.mjs` / `scripts/check_orphans.mjs` when docs change, leave <=2-line pointers in `.viber/settled.md`, and refresh `.viber/session/HANDOFF.md` before ending.

---

## 4. Three-Layer Architecture & The Graduation Rule

1. **Umbrella (`viber`):** Root map (`<docs-root>/index.md`), Topology Mode, Spec Grammar (`references/spec-grammar.md`), and Session Continuity (`.viber/session/`).
2. **Thin Split Backbone:**
   - `steering-perception` — product, domain concepts, capabilities, policies.
   - `steering-topology` — repo layout, architectural tiers, dependency boundaries, and Viber doc topology.
   - `steering-tech` *(thin)* — stack, runtime doctrine, build/deploy playbooks **only** (no folder-tree dumps).
3. **Specialist Lenses (`pages`, `analysis`, `testing`, + extensible lenses):**
   Deep, narrow specs conforming to `references/spec-grammar.md` (`_context.md`, `_<primitive>/`, YAML `state`/`uses`/`basis`/`scope`, derived `index.md`, dual-use checklist).

> **Graduation Rule:** A technical rule lives briefly in `steering-tech` **only** while no Specialist Lens owns it. Once a Specialist Lens adopts that domain, delete the duplicated prose from `steering-tech` and leave a **single one-line pointer link** behind.

---

## 5. Two-Layer Memory Separation

| Layer | Location | Purpose & Rules |
|---|---|---|
| **Session Continuity** | `.viber/session/HANDOFF.md`, `.viber/session/ACTIVE.md` | **For the next agent session only:** focus, exact next step, files in flight, traps, last verification. Keep <100 lines; overwrite stale lines on handoff. Never hold product specs. |
| **Project Ledger** | `.viber/memory.md`, `.viber/settled.md`, `.viber/learnt.md` | Open questions (`memory.md`), **<=2-line pointers** to owning specs (`settled.md`), durable constraints (`learnt.md`). If `settled.md` exceeds ~80 rows or 25 KB, move closed rows into `.viber/.archive/`. |

---

## 6. Standing Behaviors

- **Ownership first, then umbrella:** Domain docs stay at `<docs-root>/`. Layout homes win over `.viber/`: generated output → `artifacts/<producer>/`, temp spikes → `scratch/<task>/`, utilities → `tools/`, operations → `scripts/`. Root-files (`AGENTS.md`, `README.md`) and production code stay untouched. Only ownerless relocatable artifacts (loose plan notes, skill state dot-dirs) route under `.viber/`.
- **Epistemic honesty:** Never silently fill unknowns; tag discovered facts as `observed | probed | stated | not found`.
- **Draft posture (`[DR]`):** Specs start `draft` and remain revisable until Implementation (`[IP]`).
- **Blast-radius check:** Before editing any shared `_<primitive>/`, run `scripts/check_specs.mjs --blast-radius <rel-path>` so silent cross-lens regressions never ship.

---

## 7. References, Templates & Validators (Load One at a Time)

| Need | File |
|---|---|
| Unified Specialist Lens Spec Grammar, Graduation Rule & `feature-driven` Promotion Law | `references/spec-grammar.md` |
| Two-Layer Memory separation & size tripwires | `references/memory.md` |
| Canonical layout, `.viber/session/`, `.gitignore` duties | `references/structure.md` |
| Ownership, activation & umbrella rerouting rules | `references/supervision.md` |
| Outcome-driven lifecycle (`[DR][IP][PP]`) & sequential vs batched posture | `references/lifecycle.md` |
| Passive file-driven orientation & impact routing | `references/router.md` |
| Templates (`session-handoff.md`, `session-active.md`, `memory.md`, `settled.md`, `learnt.md`) | `assets/templates/session-handoff.md`, `assets/templates/session-active.md`, `assets/templates/memory.md`, `assets/templates/settled.md`, `assets/templates/learnt.md` |
| Zero-dependency link & orphan validator | `scripts/check_orphans.mjs` (`node scripts/check_orphans.mjs <docs-root>`) |
| Zero-dependency frontmatter & cross-lens blast-radius inspector | `scripts/check_specs.mjs` (`node scripts/check_specs.mjs <docs-root> [--blast-radius <rel>] [--strict]`) |
