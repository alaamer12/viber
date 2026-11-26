---
name: vfresh
version: 1.0.0
description: 'Viber documentation-freshness command: audits every project-owned document, traces each claim to current code, config, tests, and explicit decisions, directly refreshes living docs including AGENTS.md, and reports historical or generated files without rewriting them. Use for /vfresh, deep doc audits, stale documentation, or whole-repo freshness checks.'
when_to_use: /vfresh, "check all docs", "refresh stale documentation", "deep audit every document", or a change that may have left AGENTS.md, README, specs, skill references, command help, or indexes stale.
argument-hint: "[optional path or doc area — default: all project-owned docs]"
viber: part
---

# vfresh — every document, current

## Contract

- Audit every project-owned document, not only `docs/`.
- Refresh living documents directly, including root `AGENTS.md` when present.
- Audit historical and generated documents, but report them without rewriting them.
- Treat code, config, schemas, tests, and explicit current decisions as evidence; never invent a source of truth.
- Finish with a complete coverage ledger and a residual sweep, not a sample.

## Runbook

1. **Inventory** tracked and untracked non-ignored files; add root instruction files even when untracked.
2. **Classify** each document as living, historical, generated, vendored, or unresolved.
3. **Extract claims** with exact file and line evidence.
4. **Trace** each claim to its current source of truth; record current, stale, partial, broken, conflicting, or unknown.
5. **Refresh** stale living documents in place; preserve voice, structure, managed blocks, and intentional history.
6. **Synchronize** every dependent copy, index, count, command example, diagram, and skill reference.
7. **Verify** links, paths, frontmatter, counts, old-claim removal, and new-claim coverage; run declared documentation checks when available.
8. **Report** coverage, changed files, preserved files, unresolved blockers, and checks run or not run.

## Non-negotiables

- Never rewrite history to match today.
- Never hand-edit generated output; report its source and generator.
- Never turn `AGENTS.md` into an encyclopedia: keep obligations and pointers, preserve foreign managed blocks, and invent no defaults.
- Let subagents report drift; let the parent reconcile and edit.
- If evidence conflicts, report the conflict instead of silently choosing the convenient side.

## Load when detail is needed

| Need | Read |
|---|---|
| Discovery, claim ledger, classification, AGENTS.md rules, verification, report shape | `references/fresh.md` |
| The audit flow | `assets/diagrams/fresh-flow.mmd` |

## What this command is not

Not a formatter, not a code fixer, not a history rewriter, and not a generator for missing documents. It makes existing documentation tell the current truth.
