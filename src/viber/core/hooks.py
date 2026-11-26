"""Proactive advisory hooks: Git change-set rules, dedupe, and suggestion shaping."""

import hashlib
import re
import subprocess
from collections.abc import Callable
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any, Final

from viber.core.projects import project_dir_for_census
from viber.data import hooks_store
from viber.models.hooks import HookConfig, HookRule
from viber.models.schema import Census

GitRunner = Callable[[list[str], str], tuple[int, str]]

AUTO_HOOK_COMMANDS: Final = frozenset(
    {
        "skill",
        "step",
        "next",
        "deck",
        "status",
        "situation",
        "fields",
        "list",
        "stats",
        "patterns",
        "project",
        "config",
    }
)

_GIT_TIMEOUT: Final = 5
_EVIDENCE_PATH_LIMIT: Final = 20


@dataclass(frozen=True, slots=True)
class ChangedPath:
    status: str
    path: str


@dataclass(frozen=True, slots=True)
class GitSnapshot:
    head: str
    paths: tuple[ChangedPath, ...]


def _default_run_git(args: list[str], cwd: str) -> tuple[int, str]:
    try:
        result = subprocess.run(
            ["git", *args], cwd=cwd, capture_output=True, text=True,
            encoding="utf-8", errors="replace", timeout=_GIT_TIMEOUT,
        )
        return result.returncode, result.stdout
    except (OSError, UnicodeError, subprocess.TimeoutExpired):
        return 128, ""


def _parse_status(output: str) -> tuple[ChangedPath, ...]:
    tokens = output.split("\0")
    paths: list[ChangedPath] = []
    index = 0
    while index < len(tokens):
        token = tokens[index]
        index += 1
        if not token:
            continue
        status = token[:2]
        path = token[3:]
        if not path:
            continue
        paths.append(ChangedPath(status, path))
        if "R" in status or "C" in status:
            index += 1
    return tuple(paths)


def _project_prefix(project_dir: Path, run_git: GitRunner) -> str | None:
    code, output = run_git(["rev-parse", "--show-toplevel"], str(project_dir))
    if code != 0 or not output.strip():
        return None
    try:
        return project_dir.resolve().relative_to(Path(output.strip()).resolve()).as_posix()
    except ValueError:
        return None


def _project_path(path: str, prefix: str) -> str | None:
    if prefix in {"", "."}:
        return path
    if path.casefold().startswith(prefix.casefold() + "/"):
        return path[len(prefix) + 1 :]
    return None


def collect_git_snapshot(
    project_dir: Path, run_git: GitRunner = _default_run_git
) -> GitSnapshot | None:
    cwd = str(project_dir)
    prefix = _project_prefix(project_dir, run_git)
    if prefix is None:
        return None
    code, output = run_git(
        [
            "--no-optional-locks",
            "status",
            "--porcelain=v1",
            "-z",
            "--untracked-files=all",
            "--renames",
        ],
        cwd,
    )
    if code != 0:
        return None
    head_code, head = run_git(["rev-parse", "--verify", "HEAD"], cwd)
    paths = tuple(
        ChangedPath(changed.status, project_path)
        for changed in _parse_status(output)
        if (project_path := _project_path(changed.path, prefix)) is not None
    )
    return GitSnapshot(head.strip() if head_code == 0 else "unborn", paths)


@lru_cache(maxsize=256)
def _glob_regex(pattern: str) -> re.Pattern[str]:
    pattern = pattern.casefold().removeprefix("./")
    parts: list[str] = []
    index = 0
    while index < len(pattern):
        char = pattern[index]
        if char == "*":
            if index + 1 < len(pattern) and pattern[index + 1] == "*":
                index += 2
                if index < len(pattern) and pattern[index] == "/":
                    parts.append("(?:.*/)?")
                    index += 1
                else:
                    parts.append(".*")
                continue
            parts.append("[^/]*")
        elif char == "?":
            parts.append("[^/]")
        else:
            parts.append(re.escape(char))
        index += 1
    return re.compile("".join(parts))


def _matches(path: str, patterns: list[str]) -> bool:
    folded = path.casefold()
    return any(_glob_regex(pattern).fullmatch(folded) is not None for pattern in patterns)


def matched_paths(rule: HookRule, snapshot: GitSnapshot) -> list[ChangedPath]:
    condition = rule.when.git.changed_files
    return [
        changed
        for changed in snapshot.paths
        if _matches(changed.path, condition.include)
        and not _matches(changed.path, condition.exclude)
    ]


def _fingerprint(rule: HookRule, snapshot: GitSnapshot, paths: list[ChangedPath]) -> str:
    records = "\0".join(
        f"{changed.status}:{changed.path}" for changed in sorted(paths, key=_path_key)
    )
    payload = f"{rule.id}\0{snapshot.head}\0{records}"
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:20]


def _path_key(changed: ChangedPath) -> tuple[str, str]:
    return changed.path.casefold(), changed.status


def evaluate_hooks(
    census: Census,
    census_path: Path,
    *,
    persist: bool = True,
    run_git: GitRunner = _default_run_git,
    report_git_failure: bool = False,
    config_override: HookConfig | None = None,
) -> dict[str, Any]:
    config_path, state_path = hooks_store.paths(census_path)
    warnings: list[str] = []
    try:
        config = config_override or hooks_store.load_config(config_path)
    except hooks_store.HookError as exc:
        return {"suggestions": [], "warnings": [str(exc)]}
    if not config.rules:
        if persist and state_path.is_file():
            try:
                state = hooks_store.load_state(state_path)
                if state.fingerprints:
                    hooks_store.save_state(state_path, hooks_store.HookState())
            except (hooks_store.HookError, OSError):
                pass
        return {"suggestions": [], "warnings": warnings}

    snapshot = collect_git_snapshot(project_dir_for_census(census_path), run_git)
    if snapshot is None:
        if report_git_failure:
            warnings.append("Git change-set inspection is unavailable for this project")
        return {"suggestions": [], "warnings": warnings}

    try:
        state = hooks_store.load_state(state_path) if persist else hooks_store.HookState()
    except hooks_store.HookError as exc:
        warnings.append(str(exc))
        return {"suggestions": [], "warnings": warnings}

    updated = dict(state.fingerprints)
    known_ids = {rule.id for rule in config.rules}
    for rule_id in tuple(updated):
        if rule_id not in known_ids:
            updated.pop(rule_id)

    matches: list[tuple[HookRule, list[ChangedPath], str]] = []
    for rule in sorted(config.rules, key=lambda item: (item.priority, item.id)):
        if not rule.enabled:
            updated.pop(rule.id, None)
            continue
        if rule.suggest.skill not in census.skills:
            warnings.append(
                f"hook '{rule.id}' targets unknown skill '{rule.suggest.skill}' — skipped"
            )
            updated.pop(rule.id, None)
            continue
        paths = matched_paths(rule, snapshot)
        if len(paths) < rule.when.git.changed_files.min_count:
            updated.pop(rule.id, None)
            continue
        matches.append((rule, paths, _fingerprint(rule, snapshot, paths)))

    by_skill_matches: dict[str, list[tuple[HookRule, list[ChangedPath], str]]] = {}
    for match in matches:
        by_skill_matches.setdefault(match[0].suggest.skill, []).append(match)

    suggestions: list[dict[str, Any]] = []
    displayed_ids: set[str] = set()
    for skill, skill_matches in by_skill_matches.items():
        if not any(
            state.fingerprints.get(rule.id) != fingerprint
            for rule, _, fingerprint in skill_matches
        ):
            continue
        first_rule = skill_matches[0][0]
        suggestion: dict[str, Any] = {
            "skill": skill,
            "reason": first_rule.suggest.reason,
            "rule_ids": [],
            "evidence": [],
        }
        for rule, paths, fingerprint in skill_matches:
            suggestion["rule_ids"].append(rule.id)
            suggestion["evidence"].append(
                {
                    "rule_id": rule.id,
                    "changed_files": len(paths),
                    "threshold": rule.when.git.changed_files.min_count,
                    "paths": [changed.path for changed in paths[:_EVIDENCE_PATH_LIMIT]],
                    "truncated": len(paths) > _EVIDENCE_PATH_LIMIT,
                }
            )
            if state.fingerprints.get(rule.id) != fingerprint:
                displayed_ids.add(rule.id)
        suggestions.append(suggestion)
        if len(suggestions) >= config.settings.max_suggestions:
            break

    for rule, _, fingerprint in matches:
        if rule.id in displayed_ids:
            updated[rule.id] = fingerprint
    if persist and updated != state.fingerprints:
        try:
            hooks_store.save_state(state_path, hooks_store.HookState(fingerprints=updated))
        except (hooks_store.HookError, OSError) as exc:
            warnings.append(f"cannot persist hook suppression state: {exc}")
    return {"suggestions": suggestions, "warnings": warnings}
