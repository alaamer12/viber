"""Field registry: every emitted key per command, its group, profile membership and
dependencies. The single source of truth for what `--include/--exclude/-P` can address."""

from typing import Final

from viber.models.domain import FieldSpec, Profile

_ALL: Final = frozenset(Profile)
_STD_FULL: Final = frozenset({Profile.STANDARD, Profile.FULL})


def _f(
    key: str, group: str, profiles: frozenset[Profile], depends_on: tuple[str, ...] = ()
) -> FieldSpec:
    return FieldSpec(key=key, group=group, profiles=profiles, depends_on=depends_on)


REGISTRY: Final[dict[str, tuple[FieldSpec, ...]]] = {
    "skill": (
        _f("skill", "identity", _ALL),
        _f("version", "identity", _ALL),
        _f("type", "identity", _ALL),
        _f("deck", "identity", _ALL),
        _f("path", "identity", _ALL),
        _f("owned", "identity", _STD_FULL),
        _f("recurring", "identity", _STD_FULL),
        _f("step", "identity", _ALL),
        _f("description", "purpose", _STD_FULL),
        _f("use_cases", "purpose", _STD_FULL),
        _f("fit", "fit", _STD_FULL),
        _f("long_hints", "fit", frozenset({Profile.FULL}), ("fit",)),
        _f("content", "content", _STD_FULL),
        _f("history", "history", frozenset({Profile.FULL})),
        _f("notes", "history", frozenset({Profile.FULL})),
        _f("hooks", "advisory", _STD_FULL),
    ),
    "step": (
        _f("step", "identity", _ALL),
        _f("phase", "identity", _STD_FULL),
        _f("goal", "purpose", _STD_FULL),
        _f("needs", "purpose", frozenset({Profile.FULL})),
        _f("possible_skills", "pool", _STD_FULL),
        _f("commands", "roster", _STD_FULL),
        _f("roster", "roster", _ALL),
        _f("hooks", "advisory", _STD_FULL),
    ),
    "next": (
        _f("step", "identity", _STD_FULL),
        _f("candidates", "decision", _ALL),
        _f("reasons", "decision", _ALL, ("candidates",)),
        _f("suggestion", "context", _STD_FULL, ("candidates",)),
        _f("blocked", "context", _STD_FULL),
        _f("previous", "context", _STD_FULL),
        _f("revisit", "decision", _STD_FULL),
        _f("needs", "decision", _STD_FULL),
        _f("commands", "decision", frozenset({Profile.FULL})),
        _f("long_hints", "detail", frozenset({Profile.FULL})),
        _f("hooks", "advisory", _STD_FULL),
    ),
    "deck": (
        _f("deck", "identity", _ALL),
        _f("name", "identity", _STD_FULL),
        _f("description", "purpose", _STD_FULL),
        _f("mutability", "identity", _ALL),
        _f("registry", "source", _STD_FULL),
        _f("remote", "source", _STD_FULL),
        _f("skills_count", "roster", _ALL),
        _f("skills", "roster", _STD_FULL),
        _f("decks", "roster", _ALL),
        _f("hooks", "advisory", _STD_FULL),
    ),
    "status": (
        _f("phase", "core", _ALL),
        _f("step", "core", _ALL),
        _f("total", "counts", _STD_FULL),
        _f("blocked", "counts", _STD_FULL),
        _f("unclassified", "counts", _STD_FULL),
        _f("hooks", "advisory", _STD_FULL),
    ),
    "situation": (
        _f("phase", "core", _ALL),
        _f("step", "core", _ALL),
        _f("previous", "core", _STD_FULL),
        _f("total", "counts", _STD_FULL),
        _f("blocked", "counts", _STD_FULL),
        _f("unclassified", "counts", frozenset({Profile.FULL})),
        _f("roster", "state", _STD_FULL),
        _f("usage", "state", _STD_FULL),
        _f("next", "decision", _STD_FULL),
        _f("needs", "decision", _STD_FULL),
        _f("open", "decision", _STD_FULL),
        _f("revisit", "decision", _STD_FULL),
        _f("hooks", "advisory", _STD_FULL),
    ),
    "list": (
        _f("count", "core", _ALL),
        _f("skills", "rows", _ALL),
        _f("brief", "rows", _ALL),
        _f("by", "rows", _STD_FULL),
        _f("filter", "rows", _STD_FULL),
        _f("hooks", "advisory", _STD_FULL),
    ),
    "stats": (
        _f("present", "core", _ALL),
        _f("skill", "core", _STD_FULL),
        _f("rows", "rows", _ALL),
        _f("hooks", "advisory", _STD_FULL),
    ),
    "patterns": (
        _f("present", "core", _ALL),
        _f("top", "core", _STD_FULL),
        _f("rows", "rows", _ALL),
        _f("hooks", "advisory", _STD_FULL),
    ),
    "init": (
        _f("census", "core", _ALL),
        _f("created", "core", _ALL),
        _f("resolved", "core", _ALL),
        _f("summary", "core", _ALL),
        _f("findings", "rows", _ALL),
    ),
    "registry": (
        _f("skills", "rows", _ALL),
        _f("conflicts", "rows", _ALL),
    ),
    "lint": (
        _f("summary", "core", _ALL),
        _f("findings", "rows", _STD_FULL),
    ),
    "config": (
        _f("keys", "rows", _ALL),
        _f("key", "core", _ALL),
        _f("value", "core", _ALL),
        _f("source", "detail", _STD_FULL),
        _f("default", "detail", frozenset({Profile.FULL})),
        _f("project", "source", _ALL),
        _f("user", "source", _ALL),
        _f("plugin_dirs", "source", _STD_FULL),
        _f("hooks", "advisory", _STD_FULL),
    ),
    "fields": (
        _f("fields", "rows", _ALL),
        _f("detail", "rows", _ALL),
        _f("filter", "core", _ALL),
        _f("count", "core", frozenset({Profile.FULL})),
        _f("total", "core", frozenset({Profile.FULL})),
        _f("groups", "rows", _ALL),
        _f("hooks", "advisory", _STD_FULL),
    ),
    "project": (
        _f("kind", "core", _ALL),
        _f("present", "core", _ALL),
        _f("id", "identity", _ALL),
        _f("name", "identity", _STD_FULL),
        _f("dir", "source", _STD_FULL),
        _f("census", "source", frozenset({Profile.FULL})),
        _f("source", "identity", _STD_FULL),
        _f("phase", "identity", _ALL),
        _f("step", "identity", _ALL),
        _f("stored_id_differs", "identity", _STD_FULL),
        _f("count", "counts", _STD_FULL),
        _f("rows", "roster", _ALL),
        _f("skills", "counts", _STD_FULL),
        _f("blocked", "counts", _STD_FULL),
        _f("unclassified", "counts", _STD_FULL),
        _f("recurring_pending", "counts", _STD_FULL),
        _f("decks", "counts", _STD_FULL),
        _f("last_action", "context", _STD_FULL),
        _f("hooks", "advisory", _STD_FULL),
    ),
    "hooks": (
        _f("path", "source", _STD_FULL),
        _f("settings", "rules", _STD_FULL),
        _f("rules", "rules", _ALL),
        _f("tested", "core", _ALL),
        _f("suggestions", "advisory", _ALL),
        _f("warnings", "advisory", _ALL),
    ),
}


def specs_for(command: str) -> tuple[FieldSpec, ...]:
    return REGISTRY[command]


def known_keys(command: str) -> tuple[str, ...]:
    return tuple(s.key for s in specs_for(command))
