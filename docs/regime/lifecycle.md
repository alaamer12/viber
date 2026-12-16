# Project Lifecycle — Outcome-Driven Viber v2

> **Status:** Design draft `[DR]` · Shipped as [`skills/viber/references/lifecycle.md`](../../skills/viber/references/lifecycle.md) · Diagram: [`../diagrams/lifecycle-flow.mmd`](../diagrams/lifecycle-flow.mmd).

## 1. Two Axes: Project Phase and Outcome Lifecycle

Viber separates **how rigid the project is right now** (project phase) from **what engineering outcome is being built** (lifecycle phase).

### 1.1. Project Phases (`[DR]` · `[IP]` · `[PP]`)

| Phase | Meaning | Posture |
|---|---|---|
| `[DR]` **Draft** | Concept, vision, architecture, and specs are still settling. | **Thaw posture** (`thaw`): answers remain provisional and revisable. Specs start with `state: draft`. |
| `[IP]` **In-Progress** | Core boundaries settled; building production code and verifying specs. | Structural changes require explicit ADRs (`docs/decisions/`); specs transition `draft` → `verified` (or `stale` when code changes). |
| `[PP]` **Post-Production** | Shipped system in maintenance and iteration. | Strict blast-radius checks (`check_specs.mjs --blast-radius`) before touching shared primitives. |

### 1.2. Outcome-Driven Lifecycle (Sequential vs. Batched)

The four lifecycle phases define **desired outcomes**, not a forced linear assembly line:

| Posture | When to Use | How Steps Run |
|---|---|---|
| **Sequential Rigor (100%)** | Novel, high-risk, or greenfield systems where skipping an artifact causes costly rework. | Walk each outcome and skill step-by-step, closing open topics before advancing. |
| **Batched Velocity (~90%)** | Familiar stacks, small utilities, or rapid builds where the user prefers speed. | Merge or batch compatible outcomes, or skip redundant intermediate docs. Viber never penalizes batching. |

---

## 2. Three-Layer Knowledge Architecture

Rather than stuffing all engineering details into one monolithic `steering/` tree, Viber v2 splits knowledge into three layers:

| Layer | Owns | Typical Skills / Homes |
|---|---|---|
| **1. Umbrella (`viber`)** | Root map (`docs/index.md`), Topology Mode (`project-driven` \| `feature-driven`), Spec Grammar (`spec-grammar.md`), Session Continuity (`.viber/session/`), Thin Ledger (`.viber/*.md`). | `viber` + optional utilities (`vinit`, `vcompact`, `vflow`, `vfresh`, `adapt`). |
| **2. Thin Backbone (Split Steering)** | Core product truth, repository structure, and thin runtime doctrine only. | `steering-perception` (product, domain, capabilities, policy) · `steering-topology` (repo tiers & doc topology, derived from `topology`) · `steering-tech` *(thin: stack, doctrine, playbooks only — no structure trees)*. |
| **3. Specialist Lenses** | Deep, narrow domain specs obeying the Unified Spec Grammar (`_context.md`, `_<primitive>/`, YAML `state`/`uses`/`basis`, derived `index.md`). | `pages/`, `analysis/`, `testing/`, plus any adopted domain lens (`pipelines/`, `workflows/`, `permissions/`, `api/`). |

### The Graduation Rule
A technical rule lives briefly in `steering-tech` **only while no Specialist Lens owns it**. Once a Specialist Lens (`pages`, `analysis`, `testing`, etc.) is adopted for that domain, all detailed rules **graduate** into that lens and `steering-tech` keeps only a **single one-line pointer link**.

---

## 3. Outcomes, Skills, and Optional Utilities

| Outcome Area | Project Phase | Desired Outcome | Typical Skills |
|---|---|---|---|
| **Idea & Understanding** | `[DR]` | Turn a raw concept into written intent, competitive awareness, perception docs, and an agent rulebook (`AGENTS.md`). | `idea-md`, `reveal`, `steering-perception`, `agents-md` |
| **Vision** | `[DR]` | Define the page universe, prototype key flows, and eliminate visual clutter. | `pages`, `prototype`, `denoise`, `anti-slop` |
| **Project Foundation** | `[DR]` | Settle code/doc topology, layer ownership contracts, thin tech doctrine, and specialist primitive specs. | `steering-topology`, `steering-tech`, `contract`, `pvc`, `states`, `styling`, `typing`, `analysis`, `testing` |
| **Implementation** | `[IP]` | Build, verify, review, refactor, and ship tested code while keeping specs (`state: verified`) and handoffs current. | `implement`, `test`, `dbug`, `fix`, `code-review`, `refactor`, `update`, `commit`, `gh` |
| **Shared (Any Phase)** | Any | Stress-test decisions, resolve open topics, extend Viber, capture mistakes. | `grill-me`, `close-topics`, `thaw`, `mistakes`, `adapt` |

### Optional Sibling Utilities (On-Demand Only)
`vinit`, `vcompact`, `vflow`, `vfresh`, and `adapt` are **on-demand helpers**, never mandatory ceremony:
- Run `/vinit` to bootstrap or reconfigure `Mode` / `Topology` and `.viber/` files.
- Run `/vcompact` only when `settled.md` exceeds ~80 rows / 25 KB or cold history accumulates.
- Run `/vflow` only after a multi-step routine has actually repeated 2+ times manually.
- Run `/vfresh` after major refactors or when auditing `state` / `uses:` drift across docs.
- Run `/adapt` when a domain gap warrants adding a new Specialist Lens or skill.

---

## 4. Tracking Visibility: `pure` vs. `cli`

- **`Mode: pure` (Default):** Lifecycle progress is observed directly from `.viber/session/HANDOFF.md`, `docs/index.md`, and YAML frontmatter `state` (`draft | verified | stale | deprecated`), checked via `check_specs.mjs` and `check_orphans.mjs`. **Never** invoke `viber use`, `viber outcome`, or `viber situation`.
- **`Mode: cli` (Opt-In):** Only when `AGENTS.md` explicitly sets `Mode: cli`, track census state with `viber situation`, `viber next`, `viber use`, `viber outcome`, and `viber lint`, falling back gracefully to `pure` discipline if the CLI fails.
