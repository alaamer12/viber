# Router — Workflow Awareness (Passive Pure vs. Opt-In CLI)

Guidance layer for orienting cleanly without mechanical ceremony (`assets/diagrams/router-fit.mmd`).

## 1. Mode A: Passive Pure Router (Default)

Use when `Mode: pure` or `Mode` is omitted in `AGENTS.md`. **Never** run `viber situation`, `viber next`, `viber use`, or `viber outcome`.

1. **Read handoff first:** Open `.viber/session/HANDOFF.md` (+ `ACTIVE.md` if present) for current focus, exact next step, files in flight, and active traps.
2. **Check the root map:** Read `<docs-root>/index.md` to see active lenses, pending items, and open decisions.
3. **Load narrow context:** Open only the owning Specialist Lens or Backbone folder; ignore unrelated domains.
4. **Check impact on shared edits:** Before changing any `_<primitive>/`, run `check_specs.mjs <docs-root> --blast-radius <rel-path>` to list affected specs across lenses.
5. **Surface tripwires only when real:** Suggest `/vcompact` if `settled.md` > 80 rows / 25 KB, `/vfresh` if specs went `stale`, or `/vflow` after 2+ manual repetitions.

## 2. Mode B: Opt-In CLI Router (`Mode: cli` Only)

Use **only** when `AGENTS.md` declares `Mode: cli` and the CLI works:
- Enter/resume with `viber situation -f json` (plus `.viber/session/HANDOFF.md`).
- Inspect candidates with `viber next -f json`.
- Record real invocations with `viber use <skill>` and close them with `viber outcome <skill> <ok|fail|skip> "<evidence>"`.
- Audit census integrity with `viber lint`.
- **Fallback:** If the CLI is unavailable or errors, report the error once and fall back to **Mode A (Pure)** without hand-editing `.viber/.data/`.

## 3. Rules

- Explicit user instructions always outrank Router suggestions.
- Never load all project docs upfront; read only the owning lens or backbone slice needed for the task.
