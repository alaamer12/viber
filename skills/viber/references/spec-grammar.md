# Unified Specialist Lens Spec Grammar

Every deep documentation domain under Viber — `pages`, `analysis`, `testing`, and any future specialist lens
(`pipelines`, `workflows`, `permissions`, `api`, `events`, etc.) — obeys **one shared Spec Grammar**.

This grammar solves two structural failures observed in monolithic technical docs:
1. **Shallow omnibus docs** (e.g., stuffing testing, charts, errors, and folder maps into one 380 KB `steering/tech/`
   tree that agents skip or partially read).
2. **Silent regression across shared logic** (e.g., editing a helper or calculation used by multiple charts or
   workflows without knowing what else breaks).

---

## 1. The Six Laws of Every Specialist Lens

Every Specialist Lens skill MUST conform to these six laws so agents learn one mental model and `insource/manager.py`
/ `check_specs.mjs` can index every lens uniformly:

### Law 1 — Discovery & Epistemic Basis (`_context.md`)
Every lens begins by inspecting the real project and writing `_context.md`. Every recorded fact carries an explicit
**Basis** tag:
- `observed` — directly read from existing code, running app, database, or config.
- `probed` — verified via a read-only learning test or script execution.
- `stated` — provided by the user (not yet independently verified in code).
- `not found` — searched for and confirmed absent.

Never silently invent conventions, design tokens, routes, data shapes, or test harnesses.

### Law 2 — Abstraction–Concrete (`_<primitive>/` vs. Concrete Specs)
Anything shared by 2+ concrete specs has **exactly one abstract owner** in an underscore-prefixed directory or file:

| Lens | Shared Owners (`_*`) | Concrete Specs |
|---|---|---|
| `analysis` | `_context.md`, `_conventions.md`, `_interactions.md`, `_states.md`, `_helpers.md`, `_inputs/`, `_metrics/`, `_algorithms/` | `<area>/<chart>.md` |
| `testing` | `_context.md`, `_conventions.md`, `_invariants/`, `_fixtures/`, `_seams/` | `<subject>/<spec>.md` + `_journeys/<journey>.md` (cross-feature E2E) |
| `pages` | `_context.md`, `_conventions.md`, `_layouts/`, `_guards/`, `_states.md` | `<surface>/<route>.md` |
| *Future lens (e.g. `pipelines`)* | `_context.md`, `_sources/`, `_transforms/`, `_schedules/`, `_failure-modes.md` | `<domain>/<pipeline>.md` |

**Non-negotiable:** Concrete specs fill slots, declare exceptions, and **link their shared owners**. They NEVER
restate a shared formula, input cleaning rule, fixture definition, or invariant.

### Law 3 — Unified YAML Frontmatter (`state`, `uses`, `basis`)
Every concrete spec (and every shared primitive inside `_<primitive>/`) carries machine-readable YAML frontmatter
so `insource/manager.py` and `check_specs.mjs` can build a **Cross-Lens Dependency Graph**:

```yaml
---
name: <human-readable title or question>
lens: <analysis | testing | pages | pipelines | ...>
state: <draft | verified | stale | deprecated>
basis: <observed | probed | stated | mixed>
scope: <project | feature:<name>>
uses:
  - _inputs/listing.md
  - _algorithms/guarded-ewma.md
  - ../analysis/_algorithms/guarded-ewma.md   # cross-lens links allowed!
# Optional lens-specific metadata:
layers: [unit, integration, e2e]              # e.g., for testing lens
kind: derived                                 # e.g., for analysis lens
---
```

#### Allowed `state` Values (Lifecycle Metadata for `manager.py`)
| `state` | Meaning | Agent Behavior |
|---|---|---|
| `draft` | Written/proposed; not yet verified against implemented code or tests. | Treat as provisional intent; verify before assuming code matches. |
| `verified` | Confirmed matching current implementation/tests with evidence in `_context.md` or test run. | Authoritative source of truth. |
| `stale` | Code or upstream `uses:` dependency changed after this spec was last verified. | **Warning:** Do not trust blindly; audit and refresh before building on it. |
| `deprecated` | Superseded or slated for removal (must note replacement). | Do not build new dependencies on it; candidate for archival/pruning. |

#### Cross-Lens Blast-Radius Rule
Because `uses:` accepts relative links **across lenses** (for example, `testing/risk/flow-tests.md` declaring
`uses: [../analysis/_algorithms/guarded-ewma.md]`), modifying any shared primitive lets an agent or tool query:

```bash
node scripts/check_specs.mjs <docs-root> --blast-radius analysis/_algorithms/guarded-ewma.md
```

This immediately surfaces **every chart, test spec, page, or pipeline** affected by the change — eliminating
silent downstream regressions.

### Law 4 — Derived Map (`index.md`)
Every lens maintains a root `index.md` that is **derived from frontmatter**, never hand-invented narrative:
1. Quick pointers to `_context.md` and shared `_*.md` files.
2. Summary table of all concrete specs (derived from frontmatter: `name`, `state`, `scope`/`area`, `uses` count, link).
3. Shared primitives index (`_*` files).
4. **Not yet documented** (known items discovered in code/prototypes without a spec yet).
5. **Open decisions** (project-level unresolved questions with `id`, `decision`, `affects`).

### Law 5 — Dual-Use Checklist
Every lens ships one checklist used for **both**:
- Self-checking newly authored specs, and
- Auditing existing code/implementations for conformance (`verified` vs `stale`).

### Law 6 — Stack-Neutral Production Spec
Specs describe **production behavior, contracts, scale limits, and dynamic helper contracts** (never hard-coded
library boilerplate or prototype placeholder shortcuts). Charting libraries, test frameworks, or UI frameworks
remain outside the spec boundary unless explicitly recorded in `_context.md`.

---

## 2. The Graduation Rule (Backbone vs. Specialist Lenses)

To keep `steering-tech` lean and prevent dual ownership:

1. **Before a lens exists:** A technical concern (e.g., error handling, caching, testing policy) may live in
   `steering-tech` as a **concise doctrine principle** (typically <1 page).
2. **When a Specialist Lens is adopted:** The concern **graduates** out of `steering-tech` into its owning lens
   (e.g., `docs/testing/`, `docs/analysis/`, `docs/pages/`).
3. **Pointer left behind:** `steering-tech` deletes the duplicated prose and keeps **one pointer line**:
   `Testing rules, invariants, and scenarios → [testing/index.md](../../testing/index.md)`.
4. **Never split ownership:** If two files claim to define the same formula, error code, or invariant, it is a
   lint defect — resolve it immediately by designating one owner and converting the other into a link.

---

## 3. Topology Modes: `project-driven` vs. `feature-driven`

Different system sizes need different folder groupings. Viber supports **two first-class topologies** declared in
`AGENTS.md` (`Topology: project-driven | feature-driven`), while preserving the **exact same Spec Grammar** in both.

### Mode 1: `project-driven` (Default — Small to Large Projects)
Best when features are interconnected and engineers/agents navigate by discipline first:

```text
<docs-root>/
├── index.md                      # Root map of backbone + all active lenses
├── steering-perception/          # Product, domain, business policies
├── steering-topology/            # Architectural tiers, repo boundaries, dependency contracts
├── steering-tech/                # Thin runtime stack, doctrine, playbooks (graduated topics = links only)
├── pages/                        # Specialist Lens: UI routes & surfaces
│   ├── index.md
│   ├── _context.md · _conventions.md · _states.md
│   └── <surface>/<page>.md
├── analysis/                     # Specialist Lens: charts, metrics, algorithms
│   ├── index.md
│   ├── _context.md · _conventions.md · _helpers.md · _states.md
│   ├── _inputs/ · _metrics/ · _algorithms/
│   └── <area>/<chart>.md
└── testing/                      # Specialist Lens: invariants, fixtures, scenarios, journeys
    ├── index.md
    ├── _context.md · _invariants/ · _fixtures/ · _seams/
    ├── _journeys/                # Cross-feature E2E journeys
    └── <subject>/<spec>.md       # Tagged [unit] / [integration] / [e2e]
```

### Mode 2: `feature-driven` (Enterprise Systems with Dozens of Features)
Best when an enterprise system has many semi-autonomous features and an agent working on one feature wants
everything for that feature in one directory — **WITHOUT breaking single-ownership for shared primitives**:

```text
<docs-root>/
├── index.md                      # Root map: backbone + _shared/ + features/
├── steering-perception/
├── steering-topology/
├── steering-tech/
├── _shared/                      # MANDATORY promotion home for any owner used by 2+ features
│   ├── analysis/                 # Shared _inputs/, _metrics/, _algorithms/, _conventions.md, _helpers.md
│   ├── testing/                  # Shared _invariants/, _fixtures/, _seams/, _journeys/ (cross-feature E2E)
│   └── pages/                    # Shared _layouts/, _guards/, _states.md
└── features/
    └── <feature-name>/
        ├── index.md              # Feature map linking its local lenses + _shared/ dependencies
        ├── pages/                # Feature-local routes
        ├── analysis/             # Feature-local charts (uses: [../../../_shared/analysis/_algorithms/...])
        └── testing/              # Feature-local test specs (tagged [unit]/[integration]/[e2e])
```

#### The Feature-Driven Promotion Law (Anti-Duplication Guard)
> In `feature-driven` mode, a shared owner (`_input`, `_metric`, `_algorithm`, `_invariant`, `_fixture`) may start
> inside `features/<A>/<lens>/_*` while only Feature A uses it. The moment Feature B references it, it **MUST**
> be promoted to `docs/_shared/<lens>/_*` and both features link up via `uses:`. Copy-pasting an underscore owner
> between two feature folders is forbidden.

---

## 4. Adding a New Specialist Lens (Beyond `pages`, `analysis`, `testing`)

To document a new discipline (e.g., `pipelines`, `workflows`, `permissions`, `api`, `notifications`):
1. Name the lens folder (singular or plural noun, lowercase kebab-case).
2. Define its underscore primitives (`_<primitive>/`) and concrete template (frontmatter must include `name`,
   `lens`, `state`, `basis`, `scope`, `uses`).
3. Register the lens in `AGENTS.md` (`Active specialist lenses: ...`) and root `docs/index.md`.
4. Graduate any overlapping rules out of `steering-tech` (Graduation Rule).
5. Run `node scripts/check_specs.mjs <docs-root>` to confirm zero broken `uses:` links and valid frontmatter.
