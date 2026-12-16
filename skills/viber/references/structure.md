# Viber Structure — Canonical Layout (v2)

Standard project layout for disciplined vibe-engineering: **one home per file; visibility for knowledge, disposability for outputs**.

## 1. Top-Level Homes

| Folder | Role | Git |
|---|---|---|
| **Root-files** | `README.md`, `AGENTS.md`, `.gitignore`, manifests | Committed (never moved into `.viber/`). |
| **Code (`src/` or flat)** | Application source | Committed (build outputs ignored; untouched by Viber). |
| **`<docs-root>/`** | Backbone (`steering-*`) & Specialist Lenses (`docs/` default or `.viber/docs/`) | Committed. |
| **`tools/`** | Reusable utilities; keep envs inside (`tools/.venv`) | Committed (envs/outputs ignored). |
| **`scripts/`** | Project operations/tasks (`build`, `test`, `deploy`, etc.) | Committed. |
| **`artifacts/`** | Generated screenshots, logs, builds, reports — subfolder per `<producer>/` | **Fully gitignored.** |
| **`scratch/`** | Temporary agent spikes/work — subfolder per `<task>/`, never cited | **Fully gitignored.** |
| **`.viber/`** | Umbrella state, session handoff, and thin pointer ledgers | **Committed by default.** |

## 2. `.viber/` Internal Layout

```text
.viber/
├── session/
│   ├── HANDOFF.md     # Next-session continuity (<100 lines, overwritten on handoff)
│   └── ACTIVE.md      # Current multi-step task checklist (cleared on finish)
├── memory.md          # Open / deferred questions
├── settled.md         # <=2-line pointer index to owning docs (never full specs)
├── learnt.md          # Durable project/user constraints
├── flow/<name>/       # Optional /vflow workflows
├── .compact/<id>/     # Optional /vcompact restorable archives
└── .data/             # Mode: cli only (viber.json, telemetry.db, hooks.json)
```

Also absorbs tool/skill dot-dirs (e.g., `.viber/.iwts/`) so project root stays clean.

## 3. Documentation Topologies (`<docs-root>/`)

- **`project-driven` (default):** `<docs-root>/<lens>/_*` for shared primitives and `<docs-root>/<lens>/<area>/<item>.md` for concrete specs.
- **`feature-driven` (enterprise):** `<docs-root>/features/<feature>/<lens>/<item>.md`, with mandatory **Promotion Law** — any `_<primitive>` shared by 2+ features must live in `<docs-root>/_shared/<lens>/_*`.

## 4. `.gitignore` Duties

Ignore `artifacts/`, `scratch/`, `**/.venv/`, `.viber/.data/hooks-state.json`, and stack build outputs. Never blanket-ignore `.viber/`.
