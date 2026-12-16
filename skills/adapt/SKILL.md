---
name: adapt
version: 2.0.0
state: stable
specialized: none
description: 'Extends a project''s Viber setup when existing Backbone or Specialist Lens skills leave a proven gap. Walks a short ladder (existing skill -> project doc -> installable skill -> new Specialist Lens conforming to spec-grammar.md -> small project skill) and records adaptations in AGENTS.md under ## Viber. Works in both Pure and CLI modes.'
when_to_use: A recurring domain or workflow gap has no owning skill (e.g., adding a new Specialist Lens beyond pages/analysis/testing such as pipelines, workflows, or permissions), or on /adapt.
argument-hint: "[the gap, repeated need, or new Specialist Lens to add]"
---

# adapt — Grow a Project's Viber Setup Cleanly

Viber v2 keeps a **lightweight, outcome-driven foundation** (Umbrella + Thin Backbone + Unified Spec Grammar)
rather than a rigid fixed skill sequence. Projects extend it by adding **Specialist Lenses** or project-specific
skills recorded in `AGENTS.md` under `## Viber`.

## Resolution Ladder (Stop at the First Sufficient Rung)

1. **Existing Backbone or Specialist Lens skill** — check if `steering-perception`, `steering-topology`,
   `steering-tech`, `pages`, `analysis`, `testing`, or an existing deck skill already owns the job.
2. **Project document / ADR** — if the need is a one-off rule or local convention, write a doc (not a new skill).
3. **Installable external skill** — reuse a proven skill if one exists.
4. **New Specialist Lens (preferred for deep engineering domains)** — if the gap is a whole documentation domain
   beyond `[pages, analysis, testing]` (e.g., `pipelines`, `workflows`, `permissions`, `api`, `events`):
   - Conform strictly to `viber/references/spec-grammar.md` (Discovery `_context.md` with `basis`, Abstraction–Concrete
     `_<primitive>/`, unified frontmatter `name`/`lens`/`state`/`basis`/`scope`/`uses`, derived `index.md`, dual-use checklist).
   - Support both `project-driven` and `feature-driven` (`docs/_shared/<lens>/`) topologies.
   - Apply the **Graduation Rule**: remove duplicated rules from `steering-tech` and leave a 1-line pointer.
   - Register the lens in `AGENTS.md` (`Active specialist lenses: ...`) and root `docs/index.md`.
5. **Small project-specific skill** — only when rungs 1–4 genuinely fail; prefer extending the closest existing skill.

## Non-Negotiables

- Never create a skill where a single document or `AGENTS.md` rule would suffice.
- Never break the Unified Spec Grammar when introducing a new documentation domain — `check_specs.mjs` and
  `insource/manager.py` must be able to parse every new lens with zero bespoke parser hacks.
- Always record the adaptation in `AGENTS.md` under `## Viber`.
