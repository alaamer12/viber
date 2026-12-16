# Viber — `init` Command (`vinit`)

> Design draft `[DR]` · Shipped as [`skills/vinit/references/init.md`](../../skills/vinit/references/init.md) · Diagram: [`../diagrams/init-flow.mmd`](../diagrams/init-flow.mmd).

## 1. Overview

`/vinit` (also invoked as `/viber init`) bootstraps Viber v2 in a project cleanly and idempotently. Running it again updates configuration safely without ever erasing memory ledgers or session handoffs.

Unlike Viber v1, setup defaults to **`Mode: pure`** (zero CLI required) and lets the user pick the documentation topology upfront.

---

## 2. Step 1 — Mode, Topology & Docs Root (One Short Round)

Unless already specified or recorded in `AGENTS.md`, ask once with defaults:

1. **Mode:**
   - **`pure` (default, recommended):** Skill umbrella + `.viber/` session & pointer ledgers + Unified Spec Grammar. Zero CLI commands.
   - **`cli` (opt-in):** Enables `viber` CLI census (`.viber/.data/viber.json`) and SQLite telemetry.
2. **Topology:**
   - **`project-driven` (default):** `<docs-root>/<lens>/<area>/<item>.md` with shared primitives in `<docs-root>/<lens>/_*`.
   - **`feature-driven` (enterprise):** `<docs-root>/features/<feature>/<lens>/<item>.md` with cross-feature shared primitives promoted to `<docs-root>/_shared/<lens>/`.
3. **Docs Root:** Default `docs/` (or `.viber/docs/` if the user prefers docs nested under `.viber/`).

---

## 3. Step 2 — Bootstrap `.viber/` & `.gitignore`

1. **Agent Session Continuity (create only if missing):**
   - `.viber/session/HANDOFF.md` (from `skills/viber/assets/templates/session-handoff.md`)
   - `.viber/session/ACTIVE.md` (from `skills/viber/assets/templates/session-active.md`)
2. **Project Conversational Ledger (create only if missing):**
   - `.viber/memory.md`, `.viber/settled.md`, `.viber/learnt.md` from `skills/viber/assets/templates/`.
3. **`.gitignore` Duties (`../regime/structure.md` §6):**
   - Ensure `artifacts/`, `scratch/`, `**/.venv/`, `.viber/.data/hooks-state.json`, and stack build outputs are ignored.
   - Never add a blanket `.viber/` ignore rule; preserve existing project Git policies.
4. **Root Docs Map:**
   - Create `<docs-root>/index.md` if missing, listing active backbone/lenses once adopted (no empty speculative lens folders).

---

## 4. Step 3 — Write `## Viber` Declaration in `AGENTS.md`

Add or refresh `## Viber` in root `AGENTS.md` while leaving all other sections untouched:

### Pure Mode Declaration (Default)
```markdown
## Viber
- Mode: pure
- Topology: project-driven         # or: feature-driven
- Docs root: docs/                 # or: .viber/docs/
- Session handoff: .viber/session/HANDOFF.md
- Ledger: .viber/memory.md · .viber/settled.md · .viber/learnt.md
- Active specialist lenses:        # add as adopted: pages, analysis, testing, ...
```

### CLI Mode Declaration (Opt-In Only)
Include `- Census: .viber/.data/viber.json` alongside the fields above, plus reminders to run `viber situation -f json`, `viber use` / `viber outcome`, and `viber lint` (with fallback to Pure mode if the CLI fails).

---

## 5. Step 4 — CLI Setup (Only When `Mode: cli`)

Skip this step completely in `Mode: pure` unless the user explicitly asks for a registry export.

When `Mode: cli` is active:
1. From the project root, bootstrap a missing census:
   ```sh
   viber init --skills-root "<installed-skills-root>"
   ```
   (`viber init` refuses to overwrite an existing census; `-C` targets a census file, not a directory.)
2. Optionally export skill metadata for review:
   ```sh
   viber registry --skills-root "<installed-skills-root>" -f json -o "<export-file>"
   ```
3. Personalize serving skills via `viber set <skill> doing "..."` and `viber set <skill> why "..."`, then verify with `viber lint`.

---

## 6. Step 5 — Orient on What Exists

Inspect existing docs, specs, and code without assuming anything is verified:
- Record existing unverified specs as `Needs Review` (`state: draft` until verified).
- Suggest the next high-value outcome (sequential 100% rigor or batched ~90% velocity) rather than forcing a rigid skill chain.

---

## 7. Rules

- **Never overwrite existing memory or session handoffs.**
- **Zero CLI ceremony in `pure` mode:** Do not create `.viber/.data/` or `.viber/registry.md` by default.
- **No empty scaffolding:** Only create lens or layout folders when real content needs them.
- **Ask exclusions only when relevant:** If using a deck/CLI registry, confirm any excluded skills explicitly and record `viber: separated` skills as independent.
