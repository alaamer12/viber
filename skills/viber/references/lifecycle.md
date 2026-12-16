# Project Lifecycle (Outcome-Driven Viber v2)

Standing lifecycle reference for agents operating under `viber` (`assets/diagrams/lifecycle-flow.mmd`).

## 1. Project Phases (`[DR]` · `[IP]` · `[PP]`)

| Phase | Meaning | Spec & Change Rule |
|---|---|---|
| `[DR]` **Draft** | Concept, topology, and contracts are settling. | Thaw posture: answers stay provisional and revisable. Specs start `state: draft`. |
| `[IP]` **In-Progress** | Core boundaries settled; shipping tested code. | Architectural shifts require an ADR (`docs/decisions/`); verify specs (`draft` → `verified`) or mark `stale` on code drift. |
| `[PP]` **Post-Production** | Live system in maintenance. | Run blast-radius checks (`check_specs.mjs --blast-radius`) before altering shared `_<primitive>/` owners. |

## 2. Outcome-Driven Execution

The lifecycle defines **outcomes**, not a forced linear chain:
- **Sequential (100% rigor):** Walk outcomes step-by-step on novel, high-risk, or greenfield systems.
- **Batched (~90% velocity):** Merge compatible outcomes or skip intermediate docs on familiar projects when speed fits.

| Outcome | Typical Phase | Focus | Primary Skills |
|---|---|---|---|
| **Idea & Understanding** | `[DR]` | Concept, competitive reality, product perception, agent rulebook | `idea-md`, `reveal`, `steering-perception`, `agents-md` |
| **Vision** | `[DR]` | Page universe, interactive prototype, calm UI bar | `pages`, `prototype`, `denoise`, `anti-slop` |
| **Project Foundation** | `[DR]` | Repo & doc topology, contracts, thin runtime doctrine, specialist specs | `steering-topology`, `steering-tech`, `contract`, `pvc`, `states`, `styling`, `typing`, `analysis`, `testing` |
| **Implementation** | `[IP]` | Build, test, debug, review, refactor, commit | `implement`, `test`, `dbug`, `fix`, `code-review`, `refactor`, `update`, `commit`, `gh` |
| **Shared** | Any | Pressure-test, close open topics, record lessons, extend Viber | `grill-me`, `close-topics`, `thaw`, `mistakes`, `adapt` |

## 3. Three-Layer Ownership & Graduation Rule

1. **Umbrella (`viber`):** Owns `docs/index.md`, `Topology`, `spec-grammar.md`, `.viber/session/`, and thin pointer ledgers.
2. **Thin Backbone (`steering-*`):**
   - `steering-perception`: Product, domain nouns, capabilities, policies.
   - `steering-topology`: Codebase tiers, module boundaries, and Viber doc topology (`project-driven` vs `feature-driven`).
   - `steering-tech` *(thin)*: Stack, runtime doctrine, and playbooks **only** — no directory trees.
3. **Specialist Lenses:** `pages/`, `analysis/`, `testing/`, and future lenses obeying `spec-grammar.md`.

**Graduation Rule:** Once any Specialist Lens owns a domain, delete its detailed prose from `steering-tech` and leave **one pointer line** to the lens `index.md`.

## 4. Optional Utilities & Mode Parity

- `vinit`, `vcompact`, `vflow`, `vfresh`, and `adapt` are **on-demand helpers**; never invoke them as ritual overhead.
- In **`Mode: pure` (default)**: reflect progress in `.viber/session/HANDOFF.md` and spec frontmatter `state`. Never run `viber use` or `viber outcome`.
- In **`Mode: cli` (opt-in)**: run `viber situation` / `viber next` / `viber use` / `viber outcome` / `viber lint` as declared in `AGENTS.md`, degrading cleanly to `pure` on CLI errors.
