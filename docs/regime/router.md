# Router — Workflow Awareness (Passive Pure vs. Opt-In CLI)

> **Status:** Design draft `[DR]` · Shipped as [`skills/viber/references/router.md`](../../skills/viber/references/router.md) · Diagram: [`../diagrams/router-fit.mmd`](../diagrams/router-fit.mmd).

## 1. Core Principle

**Guide the workflow without controlling it.** The Router helps the agent and user orient quickly—what is active right now, which specs are `stale` or `draft`, and what unblocked work comes next—without imposing bureaucratic accounting or overriding explicit user requests.

---

## 2. Mode A: Passive Pure Router (Default)

Active whenever `AGENTS.md` declares `Mode: pure` or omits `Mode`. **Do not** run `viber situation`, `viber next`, `viber use`, or `viber outcome`.

### Orientation Sequence (<15 seconds)
1. Read `.viber/session/HANDOFF.md` (and `.viber/session/ACTIVE.md` if present) for current focus, exact next step, files in flight, and known traps.
2. Read `<docs-root>/index.md` for active lenses, pending docs, and open decisions.
3. Read `.viber/memory.md` only if open questions block the current task.
4. Enter **only** the owning Specialist Lens or Backbone folder for the current task (skip unrelated lenses).

### Health & Blast-Radius Checks (On Demand)
- When modifying specs or shared `_<primitive>/` files, run:
  - `node skills/viber/scripts/check_specs.mjs <docs-root>` (or `--blast-radius <rel-path>`)
  - `node skills/viber/scripts/check_orphans.mjs <docs-root>`
- Surface `stale` or broken `uses:` dependencies before building on top of them.
- Suggest optional utilities (`vcompact`, `vflow`, `vfresh`, `adapt`) **only** when their concrete tripwire fires (e.g., `settled.md` > 80 rows / 25 KB, a routine repeated 2+ times, or post-refactor stale docs).

---

## 3. Mode B: Opt-In CLI Router (`Mode: cli` Only)

Active **only** when `AGENTS.md` explicitly declares `Mode: cli` and the `viber` CLI is installed.

- **Session entry / resume:** Run `viber situation -f json` before making census-backed claims, alongside reading `.viber/session/HANDOFF.md`.
- **Choosing next work:** Run `viber next -f json` to inspect unblocked roster candidates, `do:`/`why:` lines, REVISIT recurring skills, and step needs.
- **Recording real work:** Log census-registered skills with `viber use <skill>` (or batched `viber use a b c`) and close them with `viber outcome <skill> <ok|fail|skip> "<evidence>"`. Never fabricate runs or leave them dangling.
- **Integrity audit:** Run `viber lint` after census or doc edits.
- **Graceful degradation:** If the `viber` command is missing or fails, report the error once and immediately switch to **Passive Pure Router** discipline for the rest of the session. Never hand-edit `.viber/.data/viber.json` or `telemetry.db`.

---

## 4. Boundaries

- **Never override an explicit user task:** Routing offers context and warnings (`stale` specs, blast radius, missing preconditions); the user's direct request still leads.
- **Fit over ceremony:** Recommend skills by evidence (`use_cases`, problem shape, `spec-grammar.md` ownership), never to satisfy a checklist for its own sake.
