# ADR 002 — Viber v2: Pure/CLI Dual Mode, Unified Spec Grammar, and Separated Session Memory

- **Date:** 2026-12-16
- **Status:** Accepted
- **Scope:** Viber skill suite (`skills/viber`, `vinit`, `vcompact`, `vflow`, `vfresh`, `adapt`) and `docs/regime/`

## Context & Empirical Evidence

Real-world usage of Viber v1 on the **Kabrha** project (`.viber/`, 2026-11-16 to 2026-11-28) and production bug
analysis on **Snduk** exposed five structural defects:

1. **Rigid sequential enforcement vs. real workflow:** Enforcing one linear skill chain added friction without
   always outperforming batched steps (100% rigor sequentially vs. ~90% quality at much higher speed when batched).
2. **CLI accounting collapse:** Across a large multi-day Kabrha build, `telemetry.db` logged only 51 invocations
   (8 left without `outcome`), `viber.json` had `0` notes, and `projectPhase` stayed stuck on `DR` during active
   implementation. Weaker models ignore the CLI; stronger models under-report and skip batching.
3. **Dead meta-skills:** `vcompact`, `vfresh`, and `vflow` had **0 recorded invocations** in Kabrha telemetry even
   as `settled.md` grew to 91 KB and `learnt.md` to 34 KB.
4. **Memory vs. Project Spec conflation:** `memory.md` and `settled.md` turned into a 91 KB project specification
   dump while agents invented `.viber/session/` (`STATUS.md`, `CONTEXT.md`, `SNAPSHOT.md`) for real session handoff.
5. **Shallow monolithic `steering/tech/`:** In Kabrha, `steering/perception/` stayed clean (47 files, 60 KB), while
   `steering/tech/` bloated to 96 files (386.5 KB) while still missing deep implementation-grade specs (such as
   chart calculation dependency graphs, which caused silent cross-chart bugs in Snduk).

## Decision

1. **Dual-Mode Viber (`pure` default, `cli` opt-in):** Default to zero-CLI `pure` mode (`references/modes.md`);
   keep `cli` mode opt-in with graceful fallback to `pure`.
2. **Three-Layer Knowledge Architecture:** Umbrella (`viber`) + Thin Split Backbone (`steering-perception`,
   `steering-topology`, thin `steering-tech`) + Specialist Lenses (`pages`, `analysis`, `testing`, extensible).
3. **Unified Spec Grammar (`references/spec-grammar.md`):** Standardize the `analysis.zip` Abstraction–Concrete
   pattern across all Specialist Lenses (`_context.md` basis, `_<primitive>/` single owners, `state`/`uses`/`basis`
   YAML frontmatter for `insource/manager.py` & `check_specs.mjs`, derived `index.md`, dual-use checklist).
4. **Graduation Rule:** Technical topics graduate out of `steering-tech` into Specialist Lenses upon adoption,
   leaving a 1-line pointer behind.
5. **Topology Modes (`project-driven` vs. `feature-driven`):** Support both layouts with a mandatory
   `docs/_shared/<lens>/` Promotion Law in `feature-driven` mode so cross-feature primitives never duplicate.
6. **Two-Layer Memory (`references/memory.md`):** Formalize `.viber/session/HANDOFF.md` + `ACTIVE.md` for agent
   continuity, and restrict `settled.md` to thin <=2-line pointers with a 80-row / 25 KB compaction tripwire.
7. **On-Demand Utilities:** Reframe `vcompact`, `vflow`, and `vfresh` as optional on-demand utilities, never ceremony.

## Reversibility

- `pure` ↔ `cli`: **Two-Way Door** (1-line change in `AGENTS.md`; zero doc moves).
- `project-driven` ↔ `feature-driven`: **Moderate-cost migration** (folder moves + relative `uses:` path updates;
  verifiable via `check_specs.mjs` and `check_orphans.mjs`).
- Unified frontmatter (`state`, `uses`, `basis`): **Foundational contract (One-Way Door once `manager.py` depends on it)** —
  intentionally kept minimal and additive so every lens can adopt it incrementally.
