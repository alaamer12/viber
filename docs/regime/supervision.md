# Viber Supervision — The Umbrella Mode (v2)

> **Status:** Design draft `[DR]` · Shipped as [`skills/viber/references/supervision.md`](../../skills/viber/references/supervision.md) · Diagram: [`../diagrams/supervision-flow.mmd`](../diagrams/supervision-flow.mmd).

## 1. Core Principle

**Ownership follows the information's domain; the umbrella gathers only what has no other owner. Viber never moves what must stay to function, and never touches code.**

Viber Supervision separates **three layers** across both `Mode: pure` (default) and `Mode: cli` (opt-in):
1. **Umbrella (`.viber/`):** Session handoff (`.viber/session/`), thin pointer ledgers (`memory.md`, `settled.md`, `learnt.md`), optional flows/compaction, and ownerless relocatable notes/prototypes.
2. **Thin Backbone (`steering-perception/`, `steering-topology/`, thin `steering-tech/`):** Anchored product, topology, and runtime doctrine docs.
3. **Specialist Lenses (`pages/`, `analysis/`, `testing/`, etc.):** Anchored deep specifications following [`spec-grammar.md`](spec-grammar.md), obeying the **Graduation Rule** and `Topology` (`project-driven` vs `feature-driven` + `docs/_shared/<lens>/`).

---

## 2. Activation — How the Agent Knows

Viber supervision is active when root `AGENTS.md` contains a Viber declaration (`## Viber` section, `"This project uses Viber."`, or `"Vibe Mode On."`). Without a declaration, supervision is **off** and skills write to their normal paths.

Canonical `AGENTS.md` fields (`modes.md`):
- `Mode: pure | cli` (default `pure`)
- `Topology: project-driven | feature-driven` (default `project-driven`)
- `Docs root: docs/` (or `.viber/docs/`)
- `Active specialist lenses: ...`

Only the user enables or disables Viber; an agent never adds or strips the declaration silently.

---

## 3. Participation & the `viber` Frontmatter Tag

| Tag in `SKILL.md` | Meaning |
|---|---|
| `viber: part` | Skill participates under the umbrella; ownerless relocatable outputs go under `.viber/`. |
| `viber: separated` | Skill opts out even when registered (e.g., `personalize` writing global user config). |
| *(no tag)* | Treated as `part` if the skill is in the project's active deck / workflow (and not excluded by the user). |

In `Mode: pure`, exclusions can be noted directly in `AGENTS.md` or `.viber/learnt.md` without maintaining a heavy `.viber/registry.md`.

---

## 4. Information Ownership & Rerouting Rules

Decide **who owns the fact** before **where the file lives**:

| Content Type | Canonical Home | Supervision Action |
|---|---|---|
| Production code & build files | Project code tree (flat or `src/`) | Untouched. |
| Root-files (`AGENTS.md`, `README.md`, `.gitignore`, manifests) | Project root | Untouched (never rerouted). |
| Domain specs (`steering-*`, `pages/`, `analysis/`, `testing/`, `docs/`) | Owning skill's canonical path (`docs/` or `.viber/docs/` per `Docs root`) | Stays anchored; `settled.md` keeps a 1-line pointer (`<= 2` lines), never a copy. |
| Generated runs, logs, builds, screenshots | `artifacts/<producer>/` | Stays in `artifacts/` (gitignored). |
| Temporary experiments & spikes | `scratch/<task>/` | Stays in `scratch/` (gitignored). |
| Agent session handoff | `.viber/session/HANDOFF.md` & `ACTIVE.md` | Overwritten/pruned on handoff (<100 lines). |
| Conversational ledger | `.viber/memory.md`, `settled.md`, `learnt.md` | Maintained under `.viber/`. |
| Ownerless relocatable docs/state (loose plan notes, standalone prototypes, `.iwts/`, `.subagents/`) | `.viber/<normal-path>` | Rerouted under `.viber/` preserving relative layout. |

### The Graduation Rule
- While no Specialist Lens exists for a domain, brief doctrine principles may sit in `steering-tech/`.
- Once a Specialist Lens (`pages/`, `analysis/`, `testing/`, etc.) adopts that domain, detailed rules **graduate** into the lens and `steering-tech/` retains **one pointer line only**.

### Ambiguous or Existing Unmanaged Artifacts
When turning Viber on over a project that already has loose ownerless artifacts at root (e.g., an unowned `plans/` folder) or mixed code-and-doc outputs, **ask the user** and recommend `.viber/<normal-path>` for the relocatable knowledge part—never move silently.
