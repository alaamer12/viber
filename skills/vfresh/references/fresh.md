# vfresh — Optional Documentation Freshness & Spec Grammar Audit (Pure & CLI)

> **Optional on-demand utility:** Run when requested or after major refactors. Works identically in `Mode: pure` and `Mode: cli`.

## 1. Discover the whole documentation surface

Start from the repository root. Inventory project-owned files with read-only Git queries:

```bash
git ls-files --cached --others --exclude-standard
```

Include tracked files and untracked non-ignored files. Add root instruction files such as `AGENTS.md` even when untracked. Inspect ignored paths only far enough to classify generated, vendored, cache, and build material; do not crawl dependency trees.

Discover documents by path and role, not by one extension. Typical surfaces:

- root `README*`, `AGENTS.md`, `CONTRIBUTING*`, `CHANGELOG*`, `LICENSE*`, and other root guides;
- `docs/**`, design records, specifications, decision records, postmortems, and bug histories;
- `skills/**/SKILL.md`, skill references, templates, examples, and diagrams;
- `.github/**`, `.qoder/**`, and other project-owned automation or instruction documents;
- Markdown, MDX, reStructuredText, AsciiDoc, Mermaid, HTML, and text files that function as documentation;
- CLI help, command docstrings, field catalogs, schema descriptions, and error messages that make user-facing claims.

Do not count third-party code, dependencies, caches, build output, or generated artifacts as project-owned documents. Record them as excluded with the reason.

If the user names a path or area, audit that scope exhaustively and state the narrower coverage. Default to the entire project.

## 2. Classify before reading for freshness

Assign every inventoried document one role:

| Role | Test | Edit policy |
|---|---|---|
| Living | A reader today is expected to act on it | Refresh directly |
| Historical | It faithfully records what was true at a past time | Report; preserve |
| Generated | A source and generator own it | Report source and generator; never hand-edit |
| Vendored | A third party owns it | Report; preserve |
| Unresolved | Ownership or purpose cannot be established | Report the exact missing evidence |

Historical signals include changelogs, applied decision records, postmortems, incident reports, resolved bug records, archived specs, and compacted history. A historical document may contain stale paths or old counts without being wrong.

Generated signals include rendered SVG/HTML from source diagrams, build artifacts, generated registries, compiled documentation, snapshots, and lockfiles. Update the source or report the required generator; never patch the output.

`AGENTS.md` is living when present. If absent, report it as missing; do not create it unless the user requested creation or an established project rule requires it.

## 3. Build the claim ledger

For each living document, extract checkable claims. Record one row per claim:

```text
document:line | claim | role | source of truth | evidence | verdict | action
```

Use these verdicts:

- **Current** — the claim agrees with current evidence.
- **Stale** — the claim asserts an old fact.
- **Partial** — some of the claim is current and some is stale.
- **Broken** — a pointer, command, path, anchor, or identifier does not resolve.
- **Conflicting** — two authoritative sources disagree.
- **Unknown** — available evidence cannot settle the claim.

Never invent a claim the document does not make. Never turn a missing test into proof of behavior.

## 4. Establish the source of truth

Use the strongest available evidence for the kind of claim:

| Claim kind | Primary evidence |
|---|---|
| Implemented behavior | Current code and reachable wiring |
| Configuration or defaults | Current config schema, load path, and precedence code |
| Public interface | Current command/API definition and its tests |
| Project intent | Explicit current user decision or settled design record |
| Historical event | The historical record itself |
| Generated output | Source file plus generator configuration |
| Runtime result | Actual execution evidence; otherwise mark unknown |

Use session context as evidence only for decisions actually made in the session. Record the decision and its reason; do not infer unstated choices.

When design intent and implementation disagree, do not silently rewrite intent to match a possible defect. Record the conflict and refresh only the side whose authority is established.

## 5. Audit in bounded parallel waves

Split the inventory by document area when it is large. Give each subagent a bounded file list and require exact `file:line` evidence. Subagents report drift; they do not edit.

The parent owns:

- cross-document reconciliation;
- source-of-truth decisions;
- all edits;
- duplicate-claim removal;
- final coverage and residual sweeps.

Keep the most sensitive areas in the parent: root instructions, current user decisions, public contracts, security/privacy rules, and generated-source relationships.

## 6. Refresh living documents

Edit the owning document first, then every dependent copy. Preserve the document's language, voice, heading identity, and level of detail unless the user requested a structural change.

For every stale claim:

1. Replace it with the current fact.
2. Update examples, counts, command syntax, paths, field names, and diagrams that rely on it.
3. Remove duplicate prose that exists only to repeat another document; replace it with a pointer when appropriate.
4. Keep code identifiers, commands, paths, and quoted literals exact.
5. Re-read the changed section against its evidence.

Do not rewrite neighboring content, fix unrelated style, reorganize the tree, or turn a factual refresh into a broad editing pass.

## 7. AGENTS.md contract

Treat `AGENTS.md` as the agent rulebook, not a system overview.

- Keep obligations, reading duties, authority, boundaries, and pointers.
- Move or link explanatory detail to its owning document; do not duplicate it.
- Preserve sections, including empty-state guidance, unless the user explicitly changes the rulebook structure.
- Preserve foreign managed blocks verbatim.
- Record unanswered decisions as `pending - not assumed`; never invent defaults.
- Update `Last reviewed:` only after the rulebook is actually audited.
- Keep the file at the project root; never reroute it under `.viber/`.
- Report dead or missing references; do not create stub documents to hide them.

Use the `agents-md` skill when the refresh needs rulebook-specific judgment.

## 8. Synchronize derived meaning

A changed fact rarely lives in one file. Sweep all copies and dependents:

- README and documentation indexes;
- lifecycle, router, structure, config, and command specifications;
- shipped `SKILL.md` files and their references;
- templates, examples, and diagrams;
- CLI help, field catalogs, schema descriptions, and error text;
- tests, fixtures, snapshots, and tripwires that assert the old fact;
- generated sources and their generator configuration.

Do not edit historical records or generated output. Add a new current entry when the project keeps a changelog or decision log.

## 9. Verify

Perform both directions:

1. **Residual sweep** — search the old claim's full vocabulary, including paraphrases, identifiers, counts, paths, and command forms. Every remaining hit must be intentional and classified.
2. **Positive sweep** — confirm the new claim appears in every intended surface.
3. **Pointer check** — resolve relative links, anchors, file paths, command names, and skill references.
4. **Metadata check** — verify frontmatter names, folders, versions, descriptions, and participation tags.
5. **Inventory & Spec Grammar check** — reconcile counts, derived lens `index.md` maps, and trees; run `check_specs.mjs` and `check_orphans.mjs` when Node is available to verify YAML `state` / `basis` / `uses:` links, enforce the **Graduation Rule** in `steering-tech`, and enforce the **Promotion Law** (`docs/_shared/<lens>/`) in `feature-driven` projects.
6. **Project checks** — run declared documentation tests, lint, typecheck, or build only when relevant and available. Never install dependencies as part of the audit.
7. **Diff review** — confirm every changed line belongs to the freshness change.

State exactly which checks ran and which remain runtime unknowns.

## 10. Completion gate

Finish only when:

- every inventoried document has a role and coverage result;
- every stale living claim is refreshed or listed as a blocker with exact evidence;
- every dependent copy is reconciled;
- residual old-claim hits are zero or intentionally classified;
- changed, preserved, excluded, and unresolved files are reported;
- no generated or historical file was silently rewritten.

## 11. Report shape

```text
# vfresh — <project> — <date>

## Coverage
- discovered / audited / excluded counts
- scope and blind spots

## Changed
- file:line — old claim → current claim — evidence

## Preserved
- historical / generated / vendored files and why

## Unresolved
- conflict or unknown — exact evidence — decision needed

## Verification
- residual and positive sweeps
- links, metadata, inventories
- checks run / not run
```

Keep the report dense and factual. Do not call the documentation fresh when any living claim remains unresolved.
