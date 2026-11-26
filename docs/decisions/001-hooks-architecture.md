# Decision record — proactive hooks run inside Viber reads

- date: 2026-11-25 · commit: 2bedf32 · app-version: 1.0.0
- decided by: user + agent under dtb authority · status: active · supersedes / superseded by: none

## Decision

Viber hooks are data-driven, project-local advisory rules evaluated automatically by Viber read commands. They suggest census skills from Git changed-path conditions; they never execute skills, register native harness hooks, change exit codes, or write suppression state into the census.

### Context

The user wanted proactive moments such as a large Git change set suggesting `/commit`, documentation, or refactor work. The existing CLI had command plugins, settings, output profiles, lint findings, and telemetry, but no event runtime or changed-file collector. Native Qoder hooks were available, but the user chose a Viber-owned command surface that runs during ordinary reads.

The settled product boundaries were: suggest-only; all read commands; staged, unstaged, and untracked Git paths; fully data-driven rules; per-rule project globs; a configurable default threshold of 30; no exit-code impact; one Git condition per rule; case-insensitive globs; priority ordering capped at three suggestions; separate runtime state; empty `hooks.json` on init; dedicated management commands; and strict validation with resilient automatic reads.

### Options considered

- **Native harness hooks only** — automatic host events, but harness-specific registration and output envelopes; rejected because the user chose a Viber command surface.
- **Manual `viber hooks` scan only** — simplest and fully portable, but rejected because the user wanted automatic evaluation during normal reads.
- **Built-in hard-coded detectors** — smallest implementation, but rejected because the user chose fully data-driven rules.
- **Viber read-command evaluator with a later harness adapter (chosen)** — portable rule contract, deterministic tests, immediate value inside existing commands, and a clean future ingress boundary.

### Rationale

The chosen design keeps Viber's CLI as the sole writer and the census as project knowledge while giving hooks their own validated definition file. It avoids a general rule DSL, uses Git's stable porcelain format, and treats suggestions as advice rather than invocations. The accepted cost is that every standard/full read may perform a short Git scan and occasionally update runtime suppression state.

### Consequences

- `viber init` creates `.viber/.data/hooks.json` with no rules.
- `viber hooks list|add|remove|enable|disable|test` manages and validates rules.
- Read commands include inline `hooks` output in standard/full profiles.
- `.viber/.data/hooks-state.json` stores fingerprints and is ignored by Git.
- `viber lint` validates hook schema, rule ids, glob paths, and skill targets.
- Suggestions never create telemetry rows or change command exit codes.
- Native harness event registration remains out of scope.

### Reversal boundary

A future harness adapter should consume `src/viber/core/hooks.py` and translate its suggestions into the host envelope. Replacing read-command evaluation requires changing `AUTO_HOOK_COMMANDS`, `Globals.hook_payload`, and the output registry entries; the rule schema, Git collector, evaluator, and state format can remain unchanged.
