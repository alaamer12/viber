---
name: vinit
version: 2.0.0
state: stable
specialized: none
description: 'Viber v2 entry command: sets up Viber in a project in either Pure mode (default, zero-CLI) or CLI mode (opt-in), selects documentation topology (project-driven or feature-driven with _shared/ promotion), seeds Agent Session Continuity (.viber/session/HANDOFF.md + ACTIVE.md) and thin-pointer memory ledgers, configures .gitignore layout duties, writes the ## Viber declaration in AGENTS.md, and optionally indexes the skill registry. Safe to re-run: never erases memory or session handoffs.'
when_to_use: First Viber setup in a project, switching between Pure and CLI mode, switching topology, or on /vinit and "set up Viber here".
argument-hint: "[pure | cli] [project-driven | feature-driven]"
---

# vinit — Enter Viber v2

Safe to re-run at any time. Never overwrites existing memory ledgers or session handoffs.

## Step 1 — Choose Mode & Topology (Ask Once, Offer Defaults)

Unless already specified in the user's command or `AGENTS.md`, ask in **one short turn** with defaults:

1. **Viber Mode:**
   - **`pure` (default, recommended):** Zero CLI overhead. Uses `viber` skill + `.viber/` umbrella + Spec Grammar + `.viber/session/` continuity.
   - **`cli` (opt-in):** Enables `viber` CLI census (`viber.json`) and `telemetry.db` tracking.
2. **Documentation Topology:**
   - **`project-driven` (default — small to large projects):** `docs/<lens>/<area>/<item>.md` with shared owners in `docs/<lens>/_*`.
   - **`feature-driven` (Enterprise — dozens of features):** `docs/features/<feature>/<lens>/<item>.md` with cross-feature shared owners promoted to `docs/_shared/<lens>/`.
3. **Docs Root:** Default `docs/` (or `.viber/docs/` if the user prefers all docs nested under `.viber/`).

## Step 2 — Bootstrap `.viber/` & Layout Duties

1. Create `.viber/session/HANDOFF.md` and `.viber/session/ACTIVE.md` from `viber/assets/templates/` if absent.
2. Create thin-pointer ledgers (`.viber/memory.md`, `.viber/settled.md`, `.viber/learnt.md`) from `viber/assets/templates/` if absent.
3. Ensure `.gitignore` ignores disposable homes (`artifacts/`, `scratch/`, env/build outputs) while keeping `.viber/`
   committed by default (never blanket-ignore `.viber/`).
4. **If `Mode: cli` only:**
   - Run `viber init` to seed `.viber/.data/viber.json` if missing.
   - Optionally export and classify `.viber/registry.md` via `viber registry --skills-root "<root>"`.
   - *(In `Mode: pure`, skip CLI initialization and skip building a heavy registry unless the user explicitly asks.)*

## Step 3 — Write the `## Viber` Declaration in `AGENTS.md`

Add or refresh the `## Viber` section in `AGENTS.md` (preserving all foreign sections untouched):

```markdown
## Viber
- Mode: pure                       # pure (default) | cli
- Topology: project-driven         # project-driven | feature-driven
- Docs root: docs/
- Session handoff: .viber/session/HANDOFF.md
- Ledger: .viber/memory.md · .viber/settled.md · .viber/learnt.md
- Active specialist lenses:        # add as adopted: pages, analysis, testing, ...
```

*(If `Mode: cli`, include `- Census: .viber/.data/viber.json`.)*

## Step 4 — Orient Without Forcing Ceremony

Check what already exists in the project and propose the most relevant starting outcome — never force a rigid
skill chain. Remind the user they can walk sequentially (100% rigor) or batch steps (~90% velocity).

Full background reference: `references/init.md`, `assets/diagrams/init-flow.mmd`, and `viber/references/modes.md`.
