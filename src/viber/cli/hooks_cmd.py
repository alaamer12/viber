"""`viber hooks` — manage and test project-local advisory rule definitions."""

from collections.abc import Callable
from pathlib import Path
from typing import Any

import typer

from viber.cli.deps import (
    CensusOpt,
    ExcludeOpt,
    ForceOpt,
    FormatOpt,
    Globals,
    IncludeOpt,
    NoRichOpt,
    OutOpt,
    ProfileOpt,
    ProjectOpt,
    command,
)
from viber.core import hooks
from viber.core import lint as lint_core
from viber.data import hooks_store
from viber.data.store import CensusError
from viber.models.hooks import (
    ChangedFilesCondition,
    GitCondition,
    HookCondition,
    HookConfig,
    HookRule,
    HookSuggestion,
)
from viber.models.schema import Census
from viber.output.emit import emit


def _globals(
    census: CensusOpt,
    fmt: FormatOpt,
    out: OutOpt,
    force: ForceOpt,
    profile: ProfileOpt,
    include: IncludeOpt,
    exclude: ExcludeOpt,
    project: ProjectOpt,
    no_rich: NoRichOpt,
) -> Globals:
    return Globals(
        census, fmt, out, force, profile, include, exclude,
        no_rich=no_rich, project=project,
    )


def _load(g: Globals) -> tuple[Census, HookConfig, Path]:
    data = g.load()
    path, _ = hooks_store.paths(g.census_path)
    try:
        config = hooks_store.load_config(path)
    except hooks_store.HookError as exc:
        raise CensusError(str(exc)) from exc
    unknown = [rule.suggest.skill for rule in config.rules if rule.suggest.skill not in data.skills]
    if unknown:
        raise CensusError(f"hooks target unknown skills: {', '.join(sorted(set(unknown)))}")
    return data, config, path


def _save(path: Path, config: HookConfig) -> None:
    try:
        hooks_store.save_config(path, config)
    except (hooks_store.HookError, OSError) as exc:
        raise CensusError(str(exc)) from exc


def _clear_state(g: Globals, rule_id: str) -> None:
    _, state_path = hooks_store.paths(g.census_path)
    hooks_store.clear_rule_state(state_path, rule_id)


def _ack(g: Globals, message: str) -> int:
    emit("ack", {"message": message}, [], g.target())
    return 0


def _rule(config: HookConfig, rule_id: str) -> HookRule:
    rule = next((item for item in config.rules if item.id == rule_id), None)
    if rule is None:
        raise CensusError(f"unknown hook rule '{rule_id}' — run `viber hooks list`")
    return rule


@command
def list_cmd(
    census: CensusOpt = None,
    fmt: FormatOpt = None,
    out: OutOpt = None,
    force: ForceOpt = None,
    profile: ProfileOpt = None,
    include: IncludeOpt = None,
    exclude: ExcludeOpt = None,
    project: ProjectOpt = None,
    no_rich: NoRichOpt = False,
) -> int:
    """List project hook rules, priorities, conditions, and suggestion targets."""
    g = _globals(census, fmt, out, force, profile, include, exclude, project, no_rich)
    _, config, path = _load(g)
    payload = {
        "path": path.resolve().as_posix(),
        "settings": config.settings.model_dump(mode="json", by_alias=True),
        "rules": [rule.model_dump(mode="json", by_alias=True) for rule in config.rules],
    }
    emit("hooks", payload, g.selection_with("hooks"), g.target())
    return 0


@command
def add_cmd(
    rule_id: str = typer.Option(..., "--id", help="Stable rule id"),
    skill: str = typer.Option(..., "--skill", "-s", help="Census skill to suggest"),
    min_files: int = typer.Option(30, "--min-files", "-m", min=1, help="Changed-file threshold"),
    path_include: list[str] = typer.Option(
        [], "--path-include", "-i", help="Project-relative glob (repeat)"
    ),
    path_exclude: list[str] = typer.Option(
        [], "--path-exclude", "-x", help="Excluded glob (repeat)"
    ),
    priority: int = typer.Option(100, "--priority", help="Lower values run first"),
    reason: str = typer.Option(..., "--reason", "-r", help="Why this skill fits the signal"),
    enabled: bool = typer.Option(True, "--enabled/--disabled", help="Enable the rule"),
    census: CensusOpt = None,
    fmt: FormatOpt = None,
    out: OutOpt = None,
    force: ForceOpt = None,
    profile: ProfileOpt = None,
    include: IncludeOpt = None,
    exclude: ExcludeOpt = None,
    project: ProjectOpt = None,
    no_rich: NoRichOpt = False,
) -> int:
    """Add one Git changed-path rule; globs are case-insensitive and project-relative."""
    g = _globals(census, fmt, out, force, profile, include, exclude, project, no_rich)
    data, config, path = _load(g)
    if skill not in data.skills:
        raise CensusError(f"unknown skill '{skill}'")
    if any(rule.id == rule_id for rule in config.rules):
        raise CensusError(f"hook rule '{rule_id}' already exists")
    rule = HookRule(
        id=rule_id,
        enabled=enabled,
        priority=priority,
        when=HookCondition(
            git=GitCondition(
                changed_files=ChangedFilesCondition(
                    min_count=min_files, include=path_include or ["**/*"], exclude=path_exclude
                )
            )
        ),
        suggest=HookSuggestion(skill=skill, reason=reason),
    )
    config.rules.append(rule)
    _save(path, config)
    _clear_state(g, rule_id)
    return _ack(g, f"added hook rule '{rule_id}' -> /{skill}")


@command
def remove_cmd(
    rule_id: str = typer.Argument(help="Rule id to remove"),
    census: CensusOpt = None,
    fmt: FormatOpt = None,
    out: OutOpt = None,
    force: ForceOpt = None,
    profile: ProfileOpt = None,
    include: IncludeOpt = None,
    exclude: ExcludeOpt = None,
    project: ProjectOpt = None,
    no_rich: NoRichOpt = False,
) -> int:
    """Remove one hook rule; runtime fingerprints are pruned on the next evaluation."""
    g = _globals(census, fmt, out, force, profile, include, exclude, project, no_rich)
    _, config, path = _load(g)
    _rule(config, rule_id)
    config.rules = [rule for rule in config.rules if rule.id != rule_id]
    _save(path, config)
    _clear_state(g, rule_id)
    return _ack(g, f"removed hook rule '{rule_id}'")


def _set_enabled(
    g: Globals, rule_id: str, enabled: bool
) -> int:
    _, config, path = _load(g)
    rule = _rule(config, rule_id)
    rule.enabled = enabled
    _save(path, config)
    _clear_state(g, rule_id)
    return _ack(g, f"{'enabled' if enabled else 'disabled'} hook rule '{rule_id}'")


@command
def enable_cmd(
    rule_id: str = typer.Argument(help="Rule id to enable"),
    census: CensusOpt = None,
    fmt: FormatOpt = None,
    out: OutOpt = None,
    force: ForceOpt = None,
    profile: ProfileOpt = None,
    include: IncludeOpt = None,
    exclude: ExcludeOpt = None,
    project: ProjectOpt = None,
    no_rich: NoRichOpt = False,
) -> int:
    """Enable one hook rule."""
    g = _globals(census, fmt, out, force, profile, include, exclude, project, no_rich)
    return _set_enabled(g, rule_id, True)


@command
def disable_cmd(
    rule_id: str = typer.Argument(help="Rule id to disable"),
    census: CensusOpt = None,
    fmt: FormatOpt = None,
    out: OutOpt = None,
    force: ForceOpt = None,
    profile: ProfileOpt = None,
    include: IncludeOpt = None,
    exclude: ExcludeOpt = None,
    project: ProjectOpt = None,
    no_rich: NoRichOpt = False,
) -> int:
    """Disable one hook rule without deleting it."""
    g = _globals(census, fmt, out, force, profile, include, exclude, project, no_rich)
    return _set_enabled(g, rule_id, False)


@command
def test_cmd(
    rule_id: str | None = typer.Argument(None, help="Test one rule; omit to test all"),
    census: CensusOpt = None,
    fmt: FormatOpt = None,
    out: OutOpt = None,
    force: ForceOpt = None,
    profile: ProfileOpt = None,
    include: IncludeOpt = None,
    exclude: ExcludeOpt = None,
    project: ProjectOpt = None,
    no_rich: NoRichOpt = False,
) -> int:
    """Evaluate rules without writing suppression state; invalid rules are hard failures."""
    g = _globals(census, fmt, out, force, profile, include, exclude, project, no_rich)
    data, config, _ = _load(g)
    if rule_id is not None:
        _rule(config, rule_id)
        config.rules = [rule for rule in config.rules if rule.id == rule_id]
    findings = lint_core.check_hooks(data, g.census_path)
    errors = [finding.detail for finding in findings if finding.severity.value == "error"]
    if errors:
        raise CensusError("; ".join(errors))
    result = hooks.evaluate_hooks(
        data, g.census_path, persist=False, report_git_failure=True, config_override=config
    )
    payload: dict[str, Any] = {
        "tested": len(config.rules),
        **result,
    }
    emit("hooks", payload, g.selection_with("hooks"), g.target())
    return 0


COMMANDS: dict[str, Callable[..., None]] = {
    "list": list_cmd,
    "add": add_cmd,
    "remove": remove_cmd,
    "enable": enable_cmd,
    "disable": disable_cmd,
    "test": test_cmd,
}
