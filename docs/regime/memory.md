# Viber Memory — Two-Layer Separation (Session Continuity vs. Project Ledger)

## 1. Why Viber v2 Splits Memory into Two Strict Layers

In Viber v1, `memory.md` and `settled.md` were asked to do two incompatible jobs at once:
1. Remember **operational continuity** for the next agent session ("what am I in the middle of? what broke?").
2. Record **settled project decisions** across the whole lifecycle.

In real projects, `settled.md` grew into a 90 KB miniature specification duplicating the project docs, while agents
still had to invent a separate `.viber/session/` folder just to survive across chat turns.

Viber v2 makes this separation explicit and non-negotiable:

| Layer | Files | Audience | What Belongs Here | What Is FORBIDDEN Here |
|---|---|---|---|---|
| **Layer 1: Agent Session Continuity** | `.viber/session/HANDOFF.md`<br>`.viber/session/ACTIVE.md` | **The next AI agent session** | Current task in flight, exact next step, files currently being edited, discovered runtime gotchas/traps, active blockers, last command/test result. | Product specs, architecture essays, historical decision logs, multi-hundred-line recaps. |
| **Layer 2: Project Conversational Ledger** | `.viber/memory.md`<br>`.viber/settled.md`<br>`.viber/learnt.md` | **Human + Agent across the project** | Unanswered/deferred questions (`memory.md`), **1-line summary + pointer link** to the owning spec (`settled.md`), durable user/project constraints & preferences (`learnt.md`). | Full specification prose, copies of doc tables, temporary debugging traces. |

---

## 2. Layer 1 — Agent Session Continuity (`.viber/session/`)

### `.viber/session/HANDOFF.md`
The **first file** an agent reads when resuming a project in Pure mode (and alongside `viber situation` in CLI mode).
- **Hard cap:** Keep under **80–100 lines**. Overwrite and prune stale details on every handoff — git preserves history.
- **Required sections:**
  1. `Current Focus` (1–3 lines: what is actively being built/debugged right now)
  2. `Exact Next Step` (the concrete first action the next session should take)
  3. `Files in Flight` (paths modified or awaiting follow-up)
  4. `Active Blockers & Traps` (gotchas discovered this session so the next agent does not step on the same rake)
  5. `Last Verification` (what tests/scripts ran and their exact outcome)

### `.viber/session/ACTIVE.md` (Optional Scratch Plan)
Holds the active multi-step checklist for the *current* task only. Cleared or replaced once the task completes.

---

## 3. Layer 2 — Project Conversational Ledger

### 3.1. `.viber/memory.md` — Open & Deferred Questions
Holds questions raised during work that cannot be answered yet.
- Columns: `# | Question | Clarification | What blocks it | Raised | Status`
- Move a row out the moment it is answered (to `settled.md` **and** its owning spec).

### 3.2. `.viber/settled.md` — Thin Decision Index (Pointer, Never Copy!)
Holds answered questions **strictly as thin pointers** once propagated:
- Columns: `# | Question | Short Answer (<= 2 lines) | Owning Doc Pointer | Settled | State`
- **The Pointer Law:** If an answer requires more than 2 lines to explain, **it belongs in an owning document**
  (`steering-*`, `analysis/`, `testing/`, `pages/`, or an ADR) — NOT in `settled.md`. Put the full specification
  in the owning doc and leave a 1-line summary + markdown link in `settled.md`.
- **Size Tripwire:** When `settled.md` exceeds **80 rows or 25 KB**, flag it once and recommend running optional
  `/vcompact` to archive propagated/closed rows into `.viber/.compact/<id>/`.

### 3.3. `.viber/learnt.md` — Durable User & Project Constraints
Facts learned about how the user works or hard environmental constraints that shape future decisions (e.g.,
"User prefers lightweight self-hosted open-source over enterprise suites", "Deployment runs on Windows + PowerShell").
- Columns: `# | Fact | Evidence | Implication | Learnt`
- Do not dump general technology tutorials or spec transcripts here.

---

## 4. Recording Discipline

1. **Capture on arrival** for ledger items: open questions → `memory.md`; settled answers → owning doc first, then
   1-line pointer in `settled.md`; durable lessons → `learnt.md`.
2. **Update on handoff** for session continuity: before ending a substantial session or switching tasks, refresh
   `.viber/session/HANDOFF.md` so the next session starts cleanly in <15 seconds.
3. **Never duplicate:** One fact, one home. If `settled.md` disagrees with the owning spec, the owning spec wins
   (and `settled.md` must be fixed or marked `stale`).
4. **Provisional during `[DR]`:** Answers in Draft phase remain revisable (`thaw`). Once the project enters `[IP]`,
   reversing a structural decision requires an ADR in `docs/decisions/`.
