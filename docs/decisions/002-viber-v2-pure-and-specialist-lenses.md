# ADR 002 — Viber v2: Single-Skill Pure Architecture & Unified Spec Grammar

- **Date:** 2026-12-16
- **Status:** Accepted
- **Scope:** Core `skills/viber/` umbrella skill

## Context & Empirical Evidence

Real-world usage of retired Viber v1 on the **Kabrha** project (`.viber/`, 2026-11-16 to 2026-11-28) and production bug analysis on **Snduk** exposed five structural defects:

1. **Rigid sequential enforcement vs. real workflow:** Enforcing one linear skill chain added friction without consistently outperforming batched steps (100% rigor sequentially vs. ~90% quality at much higher speed when batched).
2. **CLI accounting collapse (retired v1 CLI):** Across a large multi-day Kabrha build, `telemetry.db` logged only 51 invocations (8 left without `outcome`), `viber.json` had `0` notes, and `projectPhase` stayed stuck on `DR` during active implementation. Weaker models ignored the CLI; stronger models under-reported.
3. **Dead meta-skills (retired v1 sibling skills):** Legacy sibling skills (`vcompact`, `vfresh`, `vflow`) recorded **0 invocations** in Kabrha telemetry even as `settled.md` grew to 91 KB and `learnt.md` to 34 KB.
4. **Memory vs. Project Spec conflation:** `memory.md` and `settled.md` turned into a 91 KB project specification dump while agents invented `.viber/session/` (`STATUS.md`, `CONTEXT.md`, `SNAPSHOT.md`) for real session handoff.
5. **Shallow monolithic `steering/tech/`:** In Kabrha, `steering/perception/` stayed clean (47 files, 60 KB), while `steering/tech/` bloated to 96 files (386.5 KB) while still missing deep implementation-grade specs (such as chart calculation dependency graphs, which caused silent cross-chart bugs in Snduk).

## Decision

1. **Single Self-Contained Pure Skill (`skills/viber/`):** Ship only the zero-CLI `viber` umbrella skill (folding `/viber init` bootstrap directly into `skills/viber/SKILL.md`). Retire the Python CLI (`src/viber/`), `viber.json` census, and separate sibling skills (`vinit`, `vcompact`, `vflow`, `vfresh`, `adapt`) to git branch `v1-archive` / tag `v1.0-archive`.
2. **Three-Layer Knowledge Architecture:** Umbrella (`viber`) + Thin Split Backbone (`steering-perception`, `steering-topology`, thin `steering-tech`) + Specialist Lenses (`pages`, `analysis`, `testing`, extensible).
3. **Unified Spec Grammar (`skills/viber/references/spec-grammar.md`):** Standardize the Abstraction–Concrete pattern across all Specialist Lenses (`_context.md` basis, `_<primitive>/` single owners, `state`/`uses`/`basis`/`scope` YAML frontmatter for `check_specs.mjs` & `insource/manager.py`, derived `index.md`, dual-use checklist).
4. **Graduation Rule:** Technical topics graduate out of `steering-tech` into Specialist Lenses upon adoption, leaving a 1-line pointer behind.
5. **Topology Modes (`project-driven` vs. `feature-driven`):** Support both layouts with a mandatory `docs/_shared/<lens>/` Promotion Law in `feature-driven` mode so cross-feature primitives never duplicate.
6. **Two-Layer Memory (`skills/viber/references/memory.md`):** Formalize `.viber/session/HANDOFF.md` + `ACTIVE.md` (<100 lines) for agent continuity, and restrict `settled.md` to thin <=2-line pointers (archiving cold rows to `.viber/.archive/` when > 80 rows or > 25 KB).

## Reversibility

- `v1-archive` branch (tag `v1.0-archive`) preserves the complete v1 CLI, sibling skills, tests, and docs if ever needed.
- `project-driven` ↔ `feature-driven`: **Moderate-cost migration** (folder moves + relative `uses:` path updates, checked via `check_specs.mjs` and `check_orphans.mjs`).
- Unified frontmatter (`name`, `lens`, `state`, `basis`, `scope`, `uses`): **Foundational contract** — intentionally minimal and additive across all lenses.
