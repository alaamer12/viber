# Viber — `hooks` (Proactive Advisory Rules)

> Data-driven Git change-set rules that suggest relevant skills during normal reads, without executing them or changing exit codes.

## 1. Overview

Viber hooks turn project state into timely advice. A rule observes the current Git change set and recommends a census skill when its threshold and path globs match. Hooks are advisory: they never invoke the skill, edit project files, block a command, or change the exit code.

`viber init` creates an empty `.viber/.data/hooks.json`. Projects add rules through the CLI; no starter rule is imposed.

```text
viber hooks add --id large-change --skill commit --min-files 30 --reason "Large change set; review and commit deliberately"
viber hooks list
viber hooks test
viber hooks disable large-change
viber hooks remove large-change
```

## 2. Execution Surface

Hooks are a Viber CLI feature, not a native harness hook adapter. They evaluate automatically when these read commands render `standard` or `full` output:

- `skill`, `step`, `next`, `deck`, `status`, `situation`
- `fields`, `list` / `ls`, `stats`, `patterns`, `now`
- `project list`, `project status`
- `config list`, `config get`, `config path`

`hooks` management commands are excluded to avoid recursive evaluation. `minimal` output omits hooks
unless the caller explicitly includes them, so it cannot consume a suppression before a richer profile
sees it.

## 3. Files

| File | Owner | Git treatment |
|---|---|---|
| `.viber/.data/hooks.json` | `viber hooks` commands | committed project policy |
| `.viber/.data/hooks-state.json` | hook evaluator | ignored runtime state |

The census remains `viber.json`; hook definitions and suppression fingerprints never enter it.

## 4. Rule Schema

```json
{
  "version": 1,
  "settings": {
    "max": 3
  },
  "rules": [
    {
      "id": "large-change",
      "enabled": true,
      "priority": 100,
      "when": {
        "git": {
          "changed_files": {
            "min": 30,
            "include": ["**/*"],
            "exclude": ["dist/**", "artifacts/**"]
          }
        }
      },
      "suggest": {
        "skill": "commit",
        "reason": "Large change set; review and commit deliberately."
      }
    }
  ]
}
```

Rules are strictly validated. Unknown keys, duplicate ids, invalid thresholds, malformed glob paths, and unknown skill targets are errors in `viber hooks` commands and `viber lint`.

## 5. Git Semantics

The collector runs read-only Git commands from the project root:

- staged changes;
- unstaged tracked changes;
- untracked non-ignored files;
- rename destinations as one changed path;
- `HEAD` as the fingerprint base, or `unborn` before the first commit.

Porcelain paths are converted to project-relative paths when the project sits below the repository root;
paths outside the project are ignored. Git uses `--no-optional-locks`; unavailable Git, non-repositories,
and timeouts silently skip automatic evaluation. `viber hooks test` reports the failure instead.

## 6. Glob Semantics

Each rule owns its `include` and `exclude` lists.

- Paths are project-relative and use forward slashes; absolute paths and `..` traversal are rejected.
- Matching is case-insensitive on every platform.
- `*` matches within one path segment.
- `?` matches one non-separator character.
- `**` matches recursively; `**/` also matches zero directories.
- `include` defaults to `**/*`.
- `exclude` defaults to no paths.

There are no hidden generated-file exclusions. A project declares its own globs.

## 7. Ordering, Merging, and Evidence

Rules sort by numeric `priority` ascending, then `id`. Matching rules are merged by suggested skill, preserving all rule ids and evidence. The project-level `settings.max` caps unique suggestions and defaults to three.

Each suggestion carries:

- skill name;
- reason from the highest-priority matching rule;
- all triggering rule ids;
- per-rule changed count, threshold, and up to 20 example paths.

## 8. Dedupe and State

A fingerprint combines rule id, `HEAD`, and the sorted path/status set. The evaluator stores a compact hash per rule in `hooks-state.json`.

- The same fingerprint is suggested once.
- A rule whose fingerprint changes can suggest again.
- A rule that stops matching clears its suppression.
- Disabled or removed rules are pruned on the next evaluation.
- State writes happen only when the fingerprint map changes and are best-effort during reads.
- Fingerprints are persisted only for rules that actually appear in output; capped-out rules remain eligible.

State failure never blocks the read command. It appears as a hook warning when persistence fails.

## 9. Output Contract

Automatic reads include:

```json
{
  "hooks": {
    "suggestions": [],
    "warnings": []
  }
}
```

Text and Rich output append a `HOOK SUGGESTIONS` section only when advice exists. Hook warnings remain visible in standard/full output. Exit codes continue to reflect the underlying command, not hook presence.

## 10. Management Commands

| Command | Purpose |
|---|---|
| `viber hooks list` | validate and list rules, priorities, conditions, and targets |
| `viber hooks add` | add one Git changed-path rule |
| `viber hooks remove <id>` | delete one rule |
| `viber hooks enable <id>` | enable one rule |
| `viber hooks disable <id>` | disable one rule without deleting it |
| `viber hooks test [id]` | show raw current matches without writing or honoring suppression state; surface Git failures |

Unknown skill targets hard-fail management/test commands. Automatic reads warn and suppress only the invalid rule so one stale target cannot break `situation` or `status`.

## 11. Boundaries

- No automatic skill execution.
- No native Qoder/harness registration or stdin event protocol.
- No general expression language, filesystem predicates, or Viber-state predicates.
- No telemetry row for a suggestion; a recommendation is not an invocation.
- No historical or generated-file mutation.
- No hook-driven exit-code changes.

## 12. Implementation Map

- Rule/state models: `src/viber/models/hooks.py`
- JSON storage: `src/viber/data/hooks_store.py`
- Git collection, globs, evaluation, dedupe: `src/viber/core/hooks.py`
- CLI management: `src/viber/cli/hooks_cmd.py`
- Read integration: `src/viber/cli/deps.py`, `read.py`, `project_cmd.py`, `config_cmd.py`
- Output registry/renderers: `src/viber/output/`
- Health validation: `src/viber/core/lint.py`
