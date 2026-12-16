# Router — Passive Workflow Awareness

Guidance layer for orienting cleanly without mechanical ceremony.

## 1. Orientation Sequence (<15 seconds)

1. **Read handoff first:** Open `.viber/session/HANDOFF.md` (+ `ACTIVE.md` if present) for current focus, exact next step, files in flight, and active traps.
2. **Check the root map:** Read `<docs-root>/index.md` to see active lenses, pending items, and open decisions.
3. **Load narrow context:** Open only the owning Specialist Lens or Backbone folder; ignore unrelated domains.
4. **Check impact on shared edits:** Before changing any `_<primitive>/`, run `node scripts/check_specs.mjs <docs-root> --blast-radius <rel-path>` to list affected specs across lenses.
5. **Surface tripwires only when real:** Suggest pruning/archiving if `settled.md` > 80 rows / 25 KB, or auditing living specs if code changed and specs look `stale`.

## 2. Rules

- Explicit user instructions always outrank Router suggestions.
- Never load all project docs upfront; read only the owning lens or backbone slice needed for the task.
- Never fabricate tracking logs or invent progress files outside `.viber/session/` and spec frontmatter `state`.
