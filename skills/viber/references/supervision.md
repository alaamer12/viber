# Viber Supervision — The Umbrella Mode (v2)

Standing rules for ownership, activation, participation, and rerouting (`assets/diagrams/supervision-flow.mmd`).

## 1. Core Rule

**Ownership follows the domain; the umbrella gathers only ownerless relocatable knowledge. Viber never moves root-files or code.**

Works identically in `Mode: pure` (default) and `Mode: cli` (opt-in). See `modes.md` and `spec-grammar.md`.

## 2. Activation

Read `AGENTS.md` at session start:
- `## Viber` (or clear statement like `"This project uses Viber."`) → **Supervision ON**.
- Read `Mode` (`pure` default | `cli`), `Topology` (`project-driven` default | `feature-driven`), and `Docs root` (`docs/` default | `.viber/docs/`).
- No declaration → **Supervision OFF**; write to normal skill paths. Never add or remove the declaration silently.

## 3. Participation

- `viber: part` (or untagged in-project skill): participates; ownerless relocatable output routes under `.viber/`.
- `viber: separated` (or explicitly excluded by the user): independent; output stays at normal path.

## 4. Ownership & Rerouting Table

| Artifact | Home | Rule |
|---|---|---|
| Code (flat or `src/`), `tools/`, `scripts/` | Project tree | Never moved or modified by Viber rules. |
| Root-files (`AGENTS.md`, `README.md`, `.gitignore`, manifests) | Project root | Never rerouted. |
| Run outputs / agent temp files | `artifacts/<producer>/` · `scratch/<task>/` | Layout homes beat `.viber/` (gitignored). |
| Backbone & Specialist Lens specs (`steering-*`, `pages/`, `analysis/`, `testing/`) | `<docs-root>/` (`project-driven` or `features/<feat>/` + `_shared/`) | Anchored at `<docs-root>/`; `.viber/settled.md` keeps a <=2-line pointer only. |
| Session continuity | `.viber/session/HANDOFF.md`, `ACTIVE.md` | Operational handoff (<100 lines), refreshed on stop/handoff. |
| Project ledger | `.viber/memory.md`, `settled.md`, `learnt.md` | Open questions, thin pointers, durable constraints. |
| Ownerless relocatable notes / skill dot-dirs (e.g., loose plan notes, `.iwts/`) | `.viber/<normal-path>` | Preserves relative path (never flattened). |

## 5. Graduation & Ambiguity Gates

- **Graduation Rule:** When a Specialist Lens owns a domain, delete detailed prose from `steering-tech/` and keep a **1-line pointer link** only.
- **Migration / mixed artifacts:** If loose ownerless artifacts already exist at root or an artifact mixes code + docs, ask the user before relocating and recommend `.viber/<normal-path>` for the knowledge part.
