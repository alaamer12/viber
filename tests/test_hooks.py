"""Proactive hook rules: schema, Git signal, dedupe, CLI, output, and lint."""

import json
from pathlib import Path
from typing import Any

import pytest
from conftest import MINI
from pydantic import ValidationError
from typer.testing import CliRunner

from viber.app import build_app
from viber.core import bootstrap, hooks
from viber.core import lint as lint_core
from viber.data import hooks_store
from viber.data.store import load_census
from viber.models.hooks import (
    ChangedFilesCondition,
    GitCondition,
    HookCondition,
    HookConfig,
    HookRule,
    HookSettings,
    HookSuggestion,
)
from viber.models.schema import Census
from viber.output.fields import known_keys

runner = CliRunner()


def _census(tmp_path: Path) -> tuple[Path, Census]:
    path = tmp_path / ".viber" / ".data" / "viber.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(MINI), encoding="utf-8")
    return path, load_census(path)


def _rule(
    rule_id: str = "large",
    skill: str = "idea-md",
    minimum: int = 2,
    priority: int = 100,
    include: list[str] | None = None,
    exclude: list[str] | None = None,
) -> HookRule:
    return HookRule(
        id=rule_id,
        priority=priority,
        when=HookCondition(
            git=GitCondition(
                changed_files=ChangedFilesCondition(
                    min_count=minimum,
                    include=include or ["**/*"],
                    exclude=exclude or [],
                )
            )
        ),
        suggest=HookSuggestion(skill=skill, reason=f"Use {skill}"),
    )


def _save_config(census_path: Path, rules: list[HookRule], maximum: int = 3) -> Path:
    path, _ = hooks_store.paths(census_path)
    hooks_store.save_config(
        path, HookConfig(settings=HookSettings(max_suggestions=maximum), rules=rules)
    )
    return path


def _git_runner(
    root: Path, output: str = "", *, head: str = "abc123", available: bool = True
):
    def run(args: list[str], cwd: str) -> tuple[int, str]:
        if not available:
            return 128, ""
        if args == ["rev-parse", "--show-toplevel"]:
            return 0, f"{root}\n"
        if args == ["rev-parse", "--verify", "HEAD"]:
            return 0, f"{head}\n"
        if args[:2] == ["--no-optional-locks", "status"]:
            return 0, output
        return 1, ""

    return run


def test_hook_schema_rejects_unknown_keys_duplicate_ids_and_bad_globs() -> None:
    with pytest.raises(ValidationError):
        HookConfig.model_validate({"version": 1, "surprise": True})
    with pytest.raises(ValidationError, match="duplicate hook rule ids"):
        HookConfig(rules=[_rule(), _rule()])
    with pytest.raises(ValidationError, match="project-relative"):
        ChangedFilesCondition(include=["/absolute/**"])
    with pytest.raises(ValidationError, match="project-relative"):
        ChangedFilesCondition(include=["C:/outside/**"])
    with pytest.raises(ValidationError, match="project-relative"):
        ChangedFilesCondition(exclude=["../other/**"])


def test_globs_are_case_insensitive_and_recursive() -> None:
    assert hooks._matches("SRC/Feature/Page.PY", ["src/**/*.py"])
    assert hooks._matches("README.md", ["**/*.md"])
    assert hooks._matches("src/page.py", ["src/*.py"])
    assert not hooks._matches("src/nested/page.py", ["src/*.py"])


def test_git_status_parser_counts_rename_destination_once() -> None:
    output = "R  new.py\0old.py\0?? New File.md\0 M src/a.py\0"
    assert hooks._parse_status(output) == (
        hooks.ChangedPath("R ", "new.py"),
        hooks.ChangedPath("??", "New File.md"),
        hooks.ChangedPath(" M", "src/a.py"),
    )


def test_git_runner_uses_utf8_with_replacement(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    captured: dict[str, Any] = {}

    class Result:
        returncode = 0
        stdout = ""

    def fake_run(*args: Any, **kwargs: Any) -> Result:
        captured.update(kwargs)
        return Result()

    monkeypatch.setattr(hooks.subprocess, "run", fake_run)
    assert hooks._default_run_git(["status"], ".") == (0, "")
    assert captured["encoding"] == "utf-8"
    assert captured["errors"] == "replace"


def test_git_snapshot_strips_project_prefix(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    project = repo / "packages" / "app"
    project.mkdir(parents=True)
    run = _git_runner(
        repo, " M packages/app/src/a.py\0?? packages/app/new.md\0 M packages/other/file.py\0"
    )
    snapshot = hooks.collect_git_snapshot(project, run)
    assert snapshot is not None
    assert snapshot.head == "abc123"
    assert [changed.path for changed in snapshot.paths] == ["src/a.py", "new.md"]


def test_evaluation_suggests_once_and_clears_when_rule_stops_matching(tmp_path: Path) -> None:
    census_path, census = _census(tmp_path)
    _save_config(census_path, [_rule()])
    run = _git_runner(tmp_path, " M a.py\0?? b.md\0")

    first = hooks.evaluate_hooks(census, census_path, run_git=run)
    assert [item["skill"] for item in first["suggestions"]] == ["idea-md"]
    assert first["suggestions"][0]["evidence"][0]["changed_files"] == 2
    _, state_path = hooks_store.paths(census_path)
    assert state_path.is_file()

    repeated = hooks.evaluate_hooks(census, census_path, run_git=run)
    assert repeated["suggestions"] == []

    changed = hooks.evaluate_hooks(
        census, census_path, run_git=_git_runner(tmp_path, " M a.py\0?? c.md\0")
    )
    assert changed["suggestions"]

    cleared = hooks.evaluate_hooks(census, census_path, run_git=_git_runner(tmp_path, " M a.py\0"))
    assert cleared["suggestions"] == []
    assert hooks_store.load_state(state_path).fingerprints == {}


def test_hooks_test_bypasses_existing_suppression(tmp_path: Path) -> None:
    census_path, census = _census(tmp_path)
    _save_config(census_path, [_rule()])
    run = _git_runner(tmp_path, " M a.py\0?? b.md\0")
    assert hooks.evaluate_hooks(census, census_path, run_git=run)["suggestions"]
    tested = hooks.evaluate_hooks(census, census_path, persist=False, run_git=run)
    assert tested["suggestions"]


def test_evaluation_merges_skills_and_caps_unique_suggestions(tmp_path: Path) -> None:
    census_path, census = _census(tmp_path)
    rules = [
        _rule("low", "idea-md", priority=200),
        _rule("high", "idea-md", priority=10),
        _rule("other", "reveal", priority=20),
        _rule("hidden", "reveal", priority=30),
    ]
    _save_config(census_path, rules, maximum=1)
    result = hooks.evaluate_hooks(
        census,
        census_path,
        persist=False,
        run_git=_git_runner(tmp_path, " M a.py\0?? b.md\0"),
    )
    assert len(result["suggestions"]) == 1
    assert result["suggestions"][0]["skill"] == "idea-md"
    assert result["suggestions"][0]["rule_ids"] == ["high", "low"]


def test_capped_out_rule_is_not_suppressed_before_it_is_shown(tmp_path: Path) -> None:
    census_path, census = _census(tmp_path)
    rules = [
        _rule("first", "idea-md", minimum=1, priority=10, include=["a.py"]),
        _rule("second", "reveal", minimum=1, priority=20),
    ]
    _save_config(census_path, rules, maximum=1)
    first = hooks.evaluate_hooks(
        census, census_path, run_git=_git_runner(tmp_path, " M a.py\0?? b.md\0")
    )
    assert [item["skill"] for item in first["suggestions"]] == ["idea-md"]
    second = hooks.evaluate_hooks(
        census, census_path, run_git=_git_runner(tmp_path, " M b.md\0")
    )
    assert [item["skill"] for item in second["suggestions"]] == ["reveal"]


def test_same_skill_merge_keeps_still_matching_suppressed_rule(tmp_path: Path) -> None:
    census_path, census = _census(tmp_path)
    rules = [
        _rule("high", "idea-md", minimum=1, priority=10, include=["a.py"]),
        _rule("low", "idea-md", minimum=1, priority=20),
    ]
    rules[0].suggest.reason = "high priority reason"
    rules[1].suggest.reason = "low priority reason"
    _save_config(census_path, rules)
    hooks.evaluate_hooks(
        census, census_path, run_git=_git_runner(tmp_path, " M a.py\0?? b.md\0")
    )
    result = hooks.evaluate_hooks(
        census, census_path, run_git=_git_runner(tmp_path, " M a.py\0?? c.md\0")
    )
    assert result["suggestions"][0]["reason"] == "high priority reason"
    assert result["suggestions"][0]["rule_ids"] == ["high", "low"]


def test_unknown_skill_warns_in_reads_and_errors_in_lint(tmp_path: Path) -> None:
    census_path, census = _census(tmp_path)
    _save_config(census_path, [_rule(skill="ghost")])
    result = hooks.evaluate_hooks(
        census,
        census_path,
        persist=False,
        run_git=_git_runner(tmp_path, " M a.py\0?? b.md\0"),
    )
    assert result["suggestions"] == []
    assert "unknown skill 'ghost'" in result["warnings"][0]
    findings = lint_core.check_hooks(census, census_path)
    assert any(f.check == "hook-skill" and f.severity.value == "error" for f in findings)


def test_git_failure_is_silent_in_reads_and_visible_in_test_mode(tmp_path: Path) -> None:
    census_path, census = _census(tmp_path)
    _save_config(census_path, [_rule()])
    silent = hooks.evaluate_hooks(
        census, census_path, run_git=_git_runner(tmp_path, available=False)
    )
    assert silent == {"suggestions": [], "warnings": []}
    visible = hooks.evaluate_hooks(
        census, census_path, persist=False, run_git=_git_runner(tmp_path, available=False),
        report_git_failure=True,
    )
    assert visible["warnings"]


def test_init_creates_empty_hooks_file(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    seed = tmp_path / "seed.json"
    seed.write_text(json.dumps(MINI), encoding="utf-8")
    monkeypatch.setattr(bootstrap, "load_seed", lambda: (load_census(seed), seed))
    target = tmp_path / "project" / ".viber" / ".data" / "viber.json"
    target.parent.mkdir(parents=True)
    result = runner.invoke(build_app(), ["init", "-C", str(target), "-nr"])
    assert result.exit_code == 0, result.output
    config_path, state_path = hooks_store.paths(target)
    assert config_path.is_file()
    assert hooks_store.load_config(config_path).rules == []
    assert not state_path.exists()


def test_init_refuses_report_output_over_hook_files(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    seed = tmp_path / "seed.json"
    seed.write_text(json.dumps(MINI), encoding="utf-8")
    monkeypatch.setattr(bootstrap, "load_seed", lambda: (load_census(seed), seed))
    target = tmp_path / "project" / ".viber" / ".data" / "viber.json"
    target.parent.mkdir(parents=True)
    output = target.parent / "hooks.json"
    result = runner.invoke(
        build_app(), ["init", "-C", str(target), "-o", str(output), "--force", "-nr"]
    )
    assert result.exit_code == 1
    assert "protected input" in result.output
    assert not target.exists()
    assert not output.exists()


def test_create_empty_does_not_leave_partial_file(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    path = tmp_path / "hooks.json"

    def fail_link(*args: Any) -> None:
        raise OSError("disk full")

    monkeypatch.setattr(hooks_store.os, "link", fail_link)
    with pytest.raises(hooks_store.HookError, match="cannot create"):
        hooks_store.create_empty(path)
    assert not path.exists()
    assert list(tmp_path.glob(".hooks.json-*.tmp")) == []


def test_hooks_management_commands(tmp_path: Path) -> None:
    census_path, _ = _census(tmp_path)
    app = build_app()
    base = ["-C", str(census_path), "-f", "json"]
    added = runner.invoke(
        app,
        ["hooks", "add", "--id", "large", "--skill", "idea-md", "--min-files", "2",
         "--reason", "Review the change", *base],
    )
    assert added.exit_code == 0, added.output
    listed = runner.invoke(app, ["hooks", "list", *base])
    assert listed.exit_code == 0, listed.output
    assert json.loads(listed.output)["rules"][0]["id"] == "large"
    assert runner.invoke(app, ["hooks", "disable", "large", *base]).exit_code == 0
    assert runner.invoke(app, ["hooks", "enable", "large", *base]).exit_code == 0
    assert runner.invoke(app, ["hooks", "remove", "large", *base]).exit_code == 0
    assert json.loads(runner.invoke(app, ["hooks", "list", *base]).output)["rules"] == []


def test_hooks_test_filters_to_requested_rule(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    census_path, _ = _census(tmp_path)
    _save_config(
        census_path,
        [_rule("first", "idea-md", minimum=1), _rule("second", "reveal", minimum=1)],
    )
    snapshot = hooks.GitSnapshot("abc123", (hooks.ChangedPath(" M", "a.py"),))
    monkeypatch.setattr(hooks, "collect_git_snapshot", lambda *args, **kwargs: snapshot)
    result = runner.invoke(
        build_app(), ["hooks", "test", "first", "-C", str(census_path), "-f", "json"]
    )
    assert result.exit_code == 0, result.output
    payload = json.loads(result.output)
    assert payload["tested"] == 1
    assert [item["rule_ids"] for item in payload["suggestions"]] == [["first"]]


def test_hooks_list_minimal_omits_source_and_settings(tmp_path: Path) -> None:
    census_path, _ = _census(tmp_path)
    _save_config(census_path, [_rule()])
    result = runner.invoke(
        build_app(), ["hooks", "list", "-C", str(census_path), "-P", "minimal", "-nr"]
    )
    assert result.exit_code == 0, result.output
    assert "large" in result.output
    assert "max suggestions" not in result.output
    assert "hooks:" not in result.output


def test_hooks_add_rejects_unknown_skill(tmp_path: Path) -> None:
    census_path, _ = _census(tmp_path)
    result = runner.invoke(
        build_app(),
        ["hooks", "add", "--id", "bad", "--skill", "ghost", "--reason", "x",
         "-C", str(census_path)],
    )
    assert result.exit_code == 1
    assert "unknown skill" in result.output


def test_read_commands_include_hooks_only_in_richer_profiles(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    census_path, _ = _census(tmp_path)
    _save_config(census_path, [_rule(minimum=1)])
    snapshot = hooks.GitSnapshot("abc123", (hooks.ChangedPath(" M", "a.py"),))
    monkeypatch.setattr(hooks, "collect_git_snapshot", lambda *args, **kwargs: snapshot)
    app = build_app()

    standard = runner.invoke(app, ["status", "-C", str(census_path), "-f", "json"])
    assert standard.exit_code == 0, standard.output
    assert json.loads(standard.output)["hooks"]["suggestions"][0]["skill"] == "idea-md"

    repeated = runner.invoke(app, ["status", "-C", str(census_path), "-f", "json"])
    assert json.loads(repeated.output)["hooks"]["suggestions"] == []

    assert runner.invoke(app, ["hooks", "disable", "large", "-C", str(census_path)]).exit_code == 0
    assert runner.invoke(app, ["hooks", "enable", "large", "-C", str(census_path)]).exit_code == 0
    reset = runner.invoke(app, ["status", "-C", str(census_path), "-f", "json"])
    assert json.loads(reset.output)["hooks"]["suggestions"]

    minimal = runner.invoke(
        app, ["status", "-C", str(census_path), "-f", "json", "-P", "minimal"]
    )
    assert "hooks" not in json.loads(minimal.output)


def test_every_auto_command_registers_hooks_output() -> None:
    for command in hooks.AUTO_HOOK_COMMANDS:
        assert "hooks" in known_keys(command)
