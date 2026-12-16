---
name: vflow
version: 2.0.0
state: stable
specialized: none
description: 'Optional on-demand Viber utility: captures a genuinely recurring multi-step workflow (done manually 2+ times) as a small 3-file mini-lifecycle under .viber/flow/{name}/ (sequence.md, lifecycle.md, lifecycle.mmd). Works in both Pure and CLI modes. Never mandatory ceremony and never overrides project policy.'
when_to_use: /vflow, "how we always do X", or when the exact same multi-step workflow has already been hand-assembled 2+ times and deserves a lightweight repeatable sequence.
argument-hint: "[create <name> | list | edit <name> | run <name>]"
---

# vflow — Optional Task-Scale Workflows (Pure & CLI Compatible)

> **Optional utility:** Only create a flow after a multi-step journey (like `add-new-chart-with-tests` or
> `release-hotfix`) has actually repeated 2+ times. Never pre-invent flows upfront.

## `create <name>`
1. **Confirm the steps:** trigger, ordered steps, owning Skill or command per step, done-gate, on-fail behavior,
   and where outputs land (obeying `spec-grammar.md` and `structure.md`).
2. Populate `.viber/flow/<name>/` from `assets/templates/`: `sequence.md` (source of truth), `lifecycle.md`, `lifecycle.mmd`.
3. Keep small (~10 steps max; split if longer).

## `list` / `edit` / `run <name>`
- `list`: summarize flows from their `lifecycle.md`.
- `edit`: update `sequence.md` first, then sync `lifecycle.md` and `lifecycle.mmd`.
- `run`: walk `sequence.md` row by row, verify done-gates, and capture operational traps in `.viber/session/HANDOFF.md`.

| Need | Read |
|---|---|
| Full spec | `references/flow.md` |
| Pipeline diagram & templates | `assets/diagrams/flow-flow.mmd` · `assets/templates/` |
