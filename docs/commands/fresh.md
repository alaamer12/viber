# Viber — `vfresh` (Documentation Freshness)

> **Optional on-demand utility (Pure & CLI):** Design draft `[DR]` · Shipped as [`skills/vfresh/references/fresh.md`](../../skills/vfresh/references/fresh.md) · Diagram: [`../diagrams/fresh-flow.mmd`](../diagrams/fresh-flow.mmd).

## 1. Overview

`vfresh` is Viber's **optional, on-demand** documentation-freshness and Spec Grammar audit Skill. It checks the whole documentation surface—not only `docs/`—against current code, configuration, schemas, tests, and explicit decisions, validates Specialist Lens YAML frontmatter (`state`, `uses`, `basis`) via `check_specs.mjs` and `check_orphans.mjs`, enforces the Graduation Rule and Feature-Driven Promotion Law, and refreshes living documents directly while preserving history and generated output. Works in both `Mode: pure` and `Mode: cli`.

```text
/vfresh                         # audit and refresh every project-owned document
/vfresh docs/regime             # exhaustively audit one named area
/vfresh AGENTS.md               # audit one named document
```

As a Viber command, its Skill name carries the `v` prefix and its `SKILL.md` declares `viber: part`.

### Core principle

**Every document is either current, intentionally historical, generated from a named source, or an explicit blocker.** Sampling is not a freshness audit.

## 2. When It Runs

Run `vfresh` when:

- the user asks to check all docs, refresh stale docs, or perform a deep documentation audit;
- a feature, refactor, rename, command change, or configuration change may have left copies behind;
- `AGENTS.md`, README, specs, skill references, command help, indexes, or diagrams disagree;
- a session ends with decisions that must update the project's living documentation.

The user may narrow the scope to a path or document. The skill then audits that scope exhaustively and states the reduced coverage.

## 3. Scope: All Project-Owned Documents

Inventory tracked and untracked non-ignored files from the repository root. Add root instruction files even when untracked. Discover documents by path and role rather than assuming one folder or extension.

Include:

- root guides and instruction files, including `AGENTS.md`;
- design docs, specs, decision records, bug histories, and postmortems;
- shipped `SKILL.md` files, references, templates, examples, and diagrams;
- project-owned automation and harness instruction documents;
- Markdown, MDX, reStructuredText, AsciiDoc, Mermaid, HTML, and text files that function as docs;
- CLI help, command docstrings, field catalogs, schema descriptions, and error messages that make user-facing claims.

Exclude dependency trees, vendored code, caches, build output, and generated artifacts from the project-owned document count. Record the exclusion and reason.

## 4. Classify Before Judging Freshness

| Role | Test | Action |
|---|---|---|
| Living | A reader today is expected to act on it | Refresh directly |
| Historical | It records what was true at a past time | Report; preserve |
| Generated | A source and generator own it | Report source and generator; never hand-edit |
| Vendored | A third party owns it | Report; preserve |
| Unresolved | Ownership or purpose is unclear | Report missing evidence |

Historical records include changelogs, applied ADRs, incident reports, resolved bug reports, archived specs, and compacted history. Old paths or counts inside them are not automatically defects.

Generated records include rendered diagrams, compiled docs, snapshots, build artifacts, and generated registries. Fix the source or report the generator; never patch the output.

`AGENTS.md` is living when present. If absent, report it as missing; do not create it unless the user requested creation or an established project rule requires it.

## 5. Source of Truth

Use evidence appropriate to the claim:

| Claim | Authority |
|---|---|
| Implemented behavior | Current reachable code |
| Config and defaults | Current schema, load path, and precedence |
| Public interface | Current command/API definition and tests |
| Project intent | Explicit current decision or settled design record |
| Historical event | The historical record |
| Generated output | Source plus generator configuration |
| Runtime result | Actual execution evidence; otherwise unknown |

Session context counts only for decisions actually made. Record the decision and reason; never infer unstated choices.

When intent and implementation disagree, record the conflict. Do not rewrite intent to match a possible defect or claim runtime behavior without evidence.

## 6. Audit Workflow

1. Inventory the full scope and classify every document.
2. Extract checkable claims with exact `file:line` evidence.
3. Trace each claim to its source of truth.
4. Record a verdict: current, stale, partial, broken, conflicting, or unknown.
5. Refresh stale living documents in place.
6. Synchronize every dependent copy, index, derived lens `index.md`, count, example, command, and diagram.
7. Run `node skills/viber/scripts/check_specs.mjs <docs-root>` and `check_orphans.mjs <docs-root>` when available; audit `state` (`verified` only with code/test evidence, otherwise `stale`), verify **Graduation Rule** compliance in `steering-tech`, and check **Promotion Law** (`docs/_shared/<lens>/`) when `Topology: feature-driven`.
8. Re-sweep old and new claims, resolve pointers, and review the diff.
9. Report coverage, changed files, remaining `stale` specs, Graduation/Promotion violations, preserved files, blockers, and verification.

Use bounded parallel agents for large inventories. Subagents report drift with evidence; the parent reconciles and performs every edit.

## 7. AGENTS.md

Treat `AGENTS.md` as the agent rulebook, not an encyclopedia.

- Keep obligations, reading duties, authority, boundaries, and pointers.
- Link explanatory detail to its owning document instead of duplicating it.
- Preserve canonical sections and empty-state guidance unless the user changes the structure.
- Preserve foreign managed blocks verbatim.
- Record unanswered decisions as `pending - not assumed`.
- Update `Last reviewed:` only after a real audit.
- Keep the file at the project root.
- Report dead references; do not create stubs to conceal them.

Use `agents-md` when the refresh needs rulebook-specific judgment.

## 8. Cross-Copy Synchronization

A stale claim may live in any of these surfaces:

- README and documentation indexes;
- lifecycle, router, structure, config, and command specs;
- shipped skills and their references;
- templates, examples, and diagrams;
- CLI help, field catalogs, schema descriptions, and error text;
- tests, fixtures, snapshots, and tripwires;
- generated sources and generator configuration.

Edit the owning living source first, then its dependents. Preserve language, voice, heading identity, and detail level. Do not turn a factual refresh into unrelated reorganization.

## 9. Verification and Done Gate

Verify both directions:

- residual sweep for every old claim and paraphrase;
- positive sweep for every new claim;
- links, anchors, paths, command names, and skill references;
- frontmatter names, folders, versions, descriptions, and participation tags;
- counts, inventories, deck membership, and trees in both directions;
- declared documentation tests, lint, typecheck, or build when relevant and available.

Finish only when every inventoried document has a role and result, every stale living claim is fixed or blocked with exact evidence, and no historical or generated file was silently rewritten.

## 10. Report

Report:

- discovered, audited, excluded, and unresolved counts;
- each changed claim as `file:line — old → new — evidence`;
- historical, generated, and vendored files preserved;
- conflicts or unknowns and the decision needed;
- checks run and checks not run.

## 11. Shipped Artifact

Shipped as `skills/vfresh/SKILL.md` with `skills/vfresh/references/fresh.md` and `skills/vfresh/assets/diagrams/fresh-flow.mmd`. The design diagram is `../diagrams/fresh-flow.mmd`.
