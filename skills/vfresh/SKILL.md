---
name: vfresh
version: 2.0.0
state: stable
specialized: none
description: 'Optional on-demand Viber documentation-freshness utility: audits project-owned docs against current code, config, and tests; validates Specialist Lens frontmatter (state, uses, basis) via check_specs.mjs and check_orphans.mjs; refreshes stale living docs including AGENTS.md; and reports historical or generated files without rewriting them. Works in both Pure and CLI modes.'
when_to_use: /vfresh, "check all docs", "refresh stale documentation", "audit spec states", or after a major refactor that may have made specs, steering docs, or AGENTS.md stale.
argument-hint: "[optional path, lens, or doc area — default: all project-owned docs]"
viber: part
---

# vfresh — Optional Documentation Freshness & State Audit (Pure & CLI)

> **Optional utility:** Run when requested or after major refactors. Works in both `pure` and `cli` modes.

## Contract
- Audit every targeted project-owned document (living, historical, generated, vendored).
- Refresh stale **living** documents in place (including `AGENTS.md` pointers); **never** rewrite history or hand-edit generated files.
- Verify **Specialist Lens Spec Grammar** health: run `check_specs.mjs` and `check_orphans.mjs` when Node is available.
- Update frontmatter `state` accurately: confirm `verified` only with code/test evidence; mark drifted specs `stale` (or fix and re-verify).
- Enforce the **Graduation Rule**: flag any duplicated domain rules still sitting in `steering-tech` after a Specialist Lens owns them.
- Enforce the **Feature-Driven Promotion Law** (when `Topology: feature-driven`): flag duplicated `_` primitives across 2+ features that belong in `docs/_shared/<lens>/`.

## Runbook
1. **Inventory** docs + run `check_orphans.mjs` and `check_specs.mjs` (if available).
2. **Classify** living vs. historical vs. generated.
3. **Trace claims** to current code, schemas, config, and tests.
4. **Refresh** stale living docs, update `state:` frontmatter, and sync derived `index.md` maps.
5. **Report** coverage, changed files, remaining `stale` specs, Graduation/Promotion violations, and checks run.

Full reference: `references/fresh.md` · `assets/diagrams/fresh-flow.mmd`.
