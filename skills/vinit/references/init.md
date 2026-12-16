# `vinit` Reference — Viber v2 Setup (Pure & CLI)

Detailed bootstrap procedure for `vinit` (`assets/diagrams/init-flow.mmd`). Safe to re-run at any time; never overwrites existing `.viber/session/` or ledger files.

## 1. Intake (Single Turn, With Defaults)

Ask only what `AGENTS.md` or the user's command did not already settle:
1. **Mode:** `pure` *(default — zero CLI)* | `cli` *(opt-in census + telemetry)*.
2. **Topology:** `project-driven` *(default)* | `feature-driven` *(enterprise `features/<feat>/<lens>/` + `_shared/<lens>/`)*.
3. **Docs Root:** `docs/` *(default)* | `.viber/docs/`.

## 2. Bootstrap `.viber/` and `.gitignore`

1. If absent, create from `viber/assets/templates/`:
   - `.viber/session/HANDOFF.md` and `.viber/session/ACTIVE.md`
   - `.viber/memory.md`, `.viber/settled.md`, `.viber/learnt.md`
2. Ensure `.gitignore` covers `artifacts/`, `scratch/`, `**/.venv/`, `.viber/.data/hooks-state.json`, and stack build dirs. Never add a blanket `.viber/` ignore.
3. Ensure `<docs-root>/index.md` exists once docs are started (avoid creating empty lens directories upfront).

## 3. Update `AGENTS.md`

Insert or refresh only the `## Viber` section (leave foreign blocks untouched):

```markdown
## Viber
- Mode: pure
- Topology: project-driven
- Docs root: docs/
- Session handoff: .viber/session/HANDOFF.md
- Ledger: .viber/memory.md · .viber/settled.md · .viber/learnt.md
- Active specialist lenses:
```

Add `- Census: .viber/.data/viber.json` only when `Mode: cli`.

## 4. `Mode: cli` Add-On (Skip in `pure`)

When `Mode: cli` is chosen:
1. Run `viber init --skills-root "<installed-skills-root>"` if `.viber/.data/viber.json` is absent (never hand-edit census JSON).
2. Optionally run `viber registry --skills-root "<installed-skills-root>" -f json` to inspect registered skills and user exclusions (`part` vs `separated`).
3. Personalize `viber set <skill> doing "..."` / `why "..."` and run `viber lint`.

## 5. Initial Orientation

Scan existing docs/code: mark existing docs `Needs Review` until audited, and propose the best starting outcome (sequential 100% rigor or batched ~90% velocity) without forcing a rigid checklist.
