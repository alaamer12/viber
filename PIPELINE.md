# Viber Development Pipeline

> How design drafts become shipped agent skills. This document governs the project's own development — Viber applied to itself.

## The two layers

| Layer | Path | Phase | Nature |
|---|---|---|---|
| Design drafts | `docs/` | [DR] Draft | Provisional. Ideas get written, grilled, refined. Thaw posture applies — nothing here is law. |
| Shipped skills | `skills/` | [IP] In-Progress | Derived product. What users install and agents execute. Lean, imperative, token-efficient. |

The docs are the source of truth for **why**. The skills are the source of truth for **what the agent does**. When they diverge, the pipeline below defines which wins and how to reconcile.

## Stages

### 1. Draft

Write or refine in `docs/`. Use `close-topics` to walk one design area at a time, `grill-me` to stress-test decisions. Open questions stay visible — never silently omit an undecided point.

- One concern per file, at full depth.
- Diagrams live in `docs/diagrams/` as `.mmd` files; docs link to them, never inline mermaid.
- The `docs/index.md` index stays current (standing instruction inside it).

### 2. Settle

A topic closes when the user decides. Record the decision in the doc (or an ADR in `docs/decisions/` for structural changes like ADR 002): what was chosen, what was rejected, why.

Settled content is stable enough to promote. Unsettled content stays in docs and does not leak into skills.

### 3. Promote

Port settled design into `skills/`. This is a **rewrite**, not a copy:

| Docs version | Skills version |
|---|---|
| Exploratory prose, alternatives, rationale | Imperative contracts: do X, then Y, gate on Z |
| Full context for a human designer | Minimal context for an agent executing a task |
| May explain the same concept twice across files | One home per concept; everything else is a link |
| Diagrams illustrate design reasoning | Diagrams show the agent's decision flow |

Promotion checklist:

1. Identify which skill owns the concern (`viber`, `vinit`, `vcompact`, `vflow`, `vfresh`, `adapt`).
2. Write or update the reference file in `skills/<name>/references/`.
3. Update `skills/<name>/SKILL.md` dispatcher if the load-table or mode changed.
4. Update `skills/<name>/assets/` or `skills/viber/scripts/` (`check_orphans.mjs`, `check_specs.mjs`) if templates, diagrams, or validators changed.
5. Add a back-link in the docs file: "Shipped as `skills/<name>/references/<file>.md`."
6. Refresh `viber.json` when owned skill versions/content change via `viber refresh <name>`.

### 4. Verify

Before shipping:

- Every relative link in changed `skills/` and `docs/` files resolves.
- Frontmatter: `name` matches folder, `version` bumped, `state: stable`, `specialized: none`, single-line `description` ≤ 1024 chars without angle-bracket tags, `SKILL.md` < 200 lines.
- `viber refresh <skill>` succeeds for modified owned skills.
- No rich imports outside `src/viber/output/display.py`: `rg "^\s*(from rich|import rich)" src/viber/` matched against `output/display.py` returns nothing.
- Run `uv run pytest` (ensuring `test_parity.py`, `test_docs_command_surface.py`, and `test_docs_skill_surface.py` pass).
- Smoke-test `node skills/viber/scripts/check_specs.mjs` and `check_orphans.mjs` against sample spec trees.

### 5. Ship

From the insource registry root:

```bash
cd F:/Projects/Agent/skills/insource
python manager.py viber
```

This resolves `viber.json` (via `../../projects/viber/viber.json`), symlinks every listed skill into all configured agent roots, and reports relinked/unchanged/failed counts.

## Sync rules

| Situation | Action |
|---|---|
| Doc changes materially (new decision, altered flow) | Re-promote the affected skill reference. |
| Skill changes (bug fix, wording, new mode) | Update the corresponding doc section. |
| Doc and skill contradict | The skill wins for agent behavior; the doc wins for design intent. Reconcile immediately. |
| New skill added/removed in seed | `viber add-skill` / `viber remove-skill`, update docs, run installer. |

## Dual-Mode Discipline & Layout

- **`Mode: pure` (Default):** Uses `skills/viber/` + `.viber/session/{HANDOFF.md,ACTIVE.md}` + thin pointer ledgers (`.viber/{memory,settled,learnt}.md`) + zero-dependency Node validators (`check_specs.mjs`, `check_orphans.mjs`). Zero CLI bookkeeping required.
- **`Mode: cli` (Opt-In):** Uses `.viber/.data/{viber.json,telemetry.db,hooks.json,config.json}` written strictly via the `viber` CLI (`init`, `set`, `log`, `note`, `add-skill`, `remove-skill`, `refresh`, `use`, `outcome`).

```text
projects/viber/
├── README.md          project identity, modes, and install
├── PIPELINE.md        this file
├── USAGE.md           Pure mode validators + CLI mode reference
├── pyproject.toml     uv/hatchling package definition (console script: viber)
├── viber.json         master seed census (Mode: cli)
├── src/viber/         optional census CLI package
├── tests/             pytest suites incl. byte-exact seed parity and doc tripwires
├── docs/              design specs & ADRs (regime/, commands/, decisions/, bugs/, diagrams/)
└── skills/            shipped v2.0.0 agent skills (viber, vinit, vcompact, vflow, vfresh, adapt)
```
