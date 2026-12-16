# Viber v2

**Pure single-skill umbrella for disciplined vibe-engineering — zero CLI, zero accounting tax.**

Viber v2 organizes project knowledge around your code through a single self-contained skill ([`skills/viber/SKILL.md`](skills/viber/SKILL.md)), a **Three-Layer Architecture** (Umbrella + Thin Split Backbone + Extensible Specialist Lenses), a **Unified Spec Grammar**, **Two-Layer Memory Separation**, and zero-dependency Node.js validators.

> Legacy Viber v1 (the Python CLI, census files, and separate sibling skills) is preserved intact on git branch `v1-archive` (tag `v1.0-archive`).

---

## Install

Install with [skills.sh](https://skills.sh) (Node.js ≥ 22.20):

```bash
npx skills add alaamer12/viber
```

Or link from the author's local registry (`F:/Projects/Agent/skills/insource`):

```bash
python manager.py skill viber
```

Run `/viber init` inside any project to configure `Topology` (`project-driven` | `feature-driven`), seed `.viber/session/` + pointer ledgers, and add the `## Viber` block to `AGENTS.md`.

---

## Three-Layer Architecture & Spec Grammar

1. **Umbrella (`skills/viber/`):** Root map (`<docs-root>/index.md`), Topology Mode (`project-driven` default or `feature-driven` with mandatory `docs/_shared/<lens>/` promotion), Spec Grammar ([`spec-grammar.md`](skills/viber/references/spec-grammar.md)), and Two-Layer Memory ([`memory.md`](skills/viber/references/memory.md)).
2. **Thin Split Backbone (`steering-*`):**
   - `steering-perception` — product, domain concepts, capabilities, policies.
   - `steering-topology` — repo tiers, boundaries, and Viber doc topology.
   - `steering-tech` *(thin)* — stack, runtime doctrine, playbooks only; obeys the **Graduation Rule** (domains owned by a Specialist Lens graduate out, leaving one pointer line).
3. **Specialist Lenses (`pages`, `analysis`, `testing`, …):** Deep specs sharing one grammar (`_context.md` basis, `_<primitive>/` single owners, YAML `state`/`uses`/`basis`/`scope` frontmatter, derived `index.md`, dual-use checklist).

---

## Zero-Dependency Validators

```bash
# Validate YAML frontmatter (state, basis, uses), cross-lens links, and unused _primitives
node skills/viber/scripts/check_specs.mjs <docs-root> --strict

# Compute transitive cross-lens blast radius before editing a shared primitive
node skills/viber/scripts/check_specs.mjs <docs-root> --blast-radius analysis/_algorithms/guarded-ewma.md

# Check for orphan markdown files or broken links
node skills/viber/scripts/check_orphans.mjs <docs-root>
```

---

## Repository Layout

```text
viber/
├── README.md
├── .gitignore
├── docs/decisions/002-viber-v2-pure-and-specialist-lenses.md
└── skills/viber/
    ├── SKILL.md
    ├── references/{spec-grammar,memory,structure,supervision,lifecycle,router}.md
    ├── assets/templates/{session-handoff,session-active,memory,settled,learnt}.md
    └── scripts/{check_orphans.mjs,check_specs.mjs}
```
