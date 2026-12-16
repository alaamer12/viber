---
name: vcompact
version: 2.0.0
state: stable
specialized: none
description: 'Optional on-demand Viber utility: archives accumulated cold history — propagated settled.md rows, superseded doc iterations, finished task trails, keeper artifacts — into a manifest-first, restorable archive under .viber/.compact/{id}/. Works in both Pure and CLI modes. Never automatic and never mandatory ceremony; use when settled.md exceeds ~80 rows / 25 KB or a project phase closes.'
when_to_use: /vcompact, "compact viber memory", "free some space", settled.md has grown past ~80 rows or 25 KB, or a project phase closes and cold records should be archived.
argument-hint: "[restore <id> | the area to compact — otherwise areas are proposed]"
---

# vcompact — Optional On-Demand Archive (Pure & CLI Compatible)

> **Optional utility:** Do not run `/vcompact` as ritual ceremony. Run it only when the user asks or a concrete
> bloat tripwire fires (e.g., `.viber/settled.md` > 80 rows or > 25 KB, or many `state: deprecated` specs accumulate).

## Compact Runbook

1. **Propose cold targets** (propagated `settled.md` rows, `state: deprecated` specs, finished trails, keeper
   artifacts). Never touch `.viber/session/HANDOFF.md`, open `memory.md` rows, or `verified`/`draft` specs.
2. **Ask on ambiguous targets** with a clear recommendation.
3. **Create unique id:** `YYYYMMDD-HHmm-<slug>`.
4. **Write manifest first:** date · trigger · reason · every moved path with its origin · restore steps.
5. **Move** files into `.viber/.compact/<id>/` preserving relative layout (never merge or destroy).
6. **Leave 1-line pointers** in the origin file and append to `.viber/.compact/index.md`.
7. **Binary-heavy batches:** ask keep (commit) vs. purge.

## Restore Runbook

`/vcompact restore <id> [paths…]` — read manifest, restore files to recorded origins, remove pointers, mark index
row restored. Ask before overwriting any occupied path.

| Need | Read |
|---|---|
| Full spec (targets, manifest fields, git treatment) | `references/compact.md` |
| Pipeline diagram | `assets/diagrams/compact-flow.mmd` |
