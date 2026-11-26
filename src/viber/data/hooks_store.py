"""Hook definition and suppression-state IO. Runtime state never enters the census."""

import json
import os
from pathlib import Path
from tempfile import NamedTemporaryFile
from typing import Any

from pydantic import ValidationError

from viber.models.hooks import HookConfig, HookState

HOOKS_FILE = "hooks.json"
HOOKS_STATE_FILE = "hooks-state.json"


class HookError(Exception):
    """Unreadable or invalid hook artifact; CLI maps management failures to exit 1."""


def paths(census_path: Path) -> tuple[Path, Path]:
    directory = census_path.parent
    return directory / HOOKS_FILE, directory / HOOKS_STATE_FILE


def load_config(path: Path) -> HookConfig:
    if not path.is_file():
        return HookConfig()
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(raw, dict):
            raise ValueError("root is not a JSON object")
        return HookConfig.model_validate(raw)
    except (OSError, ValueError, ValidationError) as exc:
        raise HookError(f"invalid hooks file {path}: {exc}") from exc


def load_state(path: Path) -> HookState:
    if not path.is_file():
        return HookState()
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(raw, dict):
            raise ValueError("root is not a JSON object")
        return HookState.model_validate(raw)
    except (OSError, ValueError, ValidationError) as exc:
        raise HookError(f"invalid hook state {path}: {exc}") from exc


def _atomic_dump(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary: Path | None = None
    try:
        with NamedTemporaryFile(
            mode="w", encoding="utf-8", newline="\n", dir=path.parent,
            prefix=f".{path.name}-", suffix=".tmp", delete=False,
        ) as stream:
            temporary = Path(stream.name)
            json.dump(data, stream, indent=2, ensure_ascii=False)
            stream.write("\n")
        os.replace(temporary, path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def save_config(path: Path, config: HookConfig) -> None:
    _atomic_dump(path, config.model_dump(mode="json", by_alias=True))


def save_state(path: Path, state: HookState) -> None:
    _atomic_dump(path, state.model_dump(mode="json", by_alias=True))


def clear_rule_state(path: Path, rule_id: str) -> None:
    if not path.is_file():
        return
    try:
        state = load_state(path)
        if rule_id in state.fingerprints:
            state.fingerprints.pop(rule_id)
            save_state(path, state)
    except (HookError, OSError):
        return


def create_empty(path: Path) -> None:
    if path.exists() or path.is_symlink():
        raise HookError(f"refusing to overwrite hooks file: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary: Path | None = None
    try:
        with NamedTemporaryFile(
            mode="w", encoding="utf-8", newline="\n", dir=path.parent,
            prefix=f".{path.name}-", suffix=".tmp", delete=False,
        ) as stream:
            temporary = Path(stream.name)
            json.dump(HookConfig().model_dump(mode="json", by_alias=True), stream, indent=2)
            stream.write("\n")
        os.link(temporary, path)
    except FileExistsError as exc:
        raise HookError(f"refusing to overwrite hooks file: {path}") from exc
    except OSError as exc:
        raise HookError(f"cannot create hooks file {path}: {exc}") from exc
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
