# Viber Structure — Canonical Project & Docs Layout (v2)

> **Status:** Design draft `[DR]` · Shipped as [`skills/viber/references/structure.md`](../../skills/viber/references/structure.md).

## 1. Core Principle

**One home per file; visibility where knowledge lives, disposability where output is born.**

The layout is a recommended default (`[DR]` thaw posture), not a cage: projects adapt code organization to their stack (`src/` or flat root folders) while keeping the git and ownership discipline of each top-level home.

---

## 2. Top-Level Project Layout

```text
<project-root>/
├── README.md · AGENTS.md · .gitignore · manifests    (committed root-files)
├── <code> / src/                                      (committed source code — outside Viber's control)
├── <docs-root>/                                       (committed; default docs/ or .viber/docs/)
├── tools/                                             (committed reusable utilities; envs/outputs ignored)
├── scripts/                                           (committed operations/tasks: build, test, deploy...)
├── artifacts/                                         (gitignored generated outputs, by <producer>/)
├── scratch/                                           (gitignored temporary agent workspace, by <task>/)
└── .viber/                                            (committed umbrella: session/, ledgers, optional .data/)
```

---

## 3. Homes and Rules

| Home | Holds | Discipline & Git |
|---|---|---|
| **Root-files** | `README.md`, `AGENTS.md`, `.gitignore`, `LICENSE`, manifests. | Committed. Never relocated into `.viber/`. |
| **Code (`src/` or flat)** | Application source (`Core/`, `Features/`, `Services/`, etc.). | Committed (`bin/`, `obj/`, `dist/`, `node_modules/` ignored). Untouched by Viber. |
| **`tools/`** | Reusable helper utilities (inspect, capture, compare, generate). | Committed. Tool envs (`tools/.venv`) stay inside `tools/` and are ignored. |
| **`scripts/`** | Project runnable operations (verb scripts or task definitions). | Committed. Scripts execute operations; tools assist work. |
| **`artifacts/`** | Built binaries, screenshots, logs, audit reports. | **Fully gitignored.** Subfolder per `<producer>/`, never flat. Durable findings graduate to docs/ledgers first. |
| **`scratch/`** | Agent spikes, dumps, half-drafted fixtures. | **Fully gitignored.** Subfolder per `<task>/`, never flat, never cited in committed docs. |
| **`.viber/`** | Umbrella state (see §4). | **Committed by default.** Never add a blanket `.viber/` ignore. |

---

## 4. `.viber/` Umbrella Layout

```text
.viber/
├── session/
│   ├── HANDOFF.md      # Operational continuity for next agent session (<100 lines)
│   └── ACTIVE.md       # Disposable current-task checklist
├── memory.md           # Layer 2: open & deferred questions
├── settled.md          # Layer 2: thin <=2-line pointer index to owning docs
├── learnt.md           # Layer 2: durable user/project constraints
├── flow/<name>/        # Optional /vflow mini-lifecycles (sequence.md, lifecycle.md, lifecycle.mmd)
├── .compact/<id>/      # Optional /vcompact manifest-first cold archives
└── .data/              # Mode: cli only (viber.json, telemetry.db, hooks.json)
```

Skill-state dot-folders that would otherwise clutter the root (e.g., `.iwts/`, `.subagents/`) live under `.viber/<normal-path>`.

---

## 5. Documentation Topology (`<docs-root>/`)

Declared in `AGENTS.md` under `## Viber` (`Topology: project-driven | feature-driven`):

### 5.1. `project-driven` *(Default)*
- `<docs-root>/index.md` — root map of backbone + active lenses.
- `<docs-root>/steering-perception/`, `steering-topology/`, `steering-tech/` — thin backbone.
- `<docs-root>/<lens>/<area>/<item>.md` — Specialist Lenses (`pages/`, `analysis/`, `testing/`, etc.) with shared primitives in `<docs-root>/<lens>/_*`.

### 5.2. `feature-driven` *(Enterprise)*
- `<docs-root>/features/<feature>/<lens>/<item>.md` — feature-local specs.
- `<docs-root>/_shared/<lens>/_*` — **Promotion Law:** any underscore primitive (`_input`, `_metric`, `_algorithm`, `_invariant`, `_fixture`) referenced by 2+ features **must** be promoted to `_shared/<lens>/`. Copy-pasting primitives across feature folders is forbidden.

---

## 6. Minimum `.gitignore` Duties

```gitignore
artifacts/
scratch/
**/.venv/
.viber/.data/hooks-state.json
# plus language build outputs (node_modules/, dist/, bin/, obj/, ...)
```

Preserve existing explicit project Git policies; never silently add `.viber/` to `.gitignore`.
