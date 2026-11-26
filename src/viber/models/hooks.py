"""Strict boundary models for project hook rules and runtime suppression state."""

from pydantic import BaseModel, ConfigDict, Field, model_validator


class HookModel(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, populate_by_name=True)


class ChangedFilesCondition(HookModel):
    min_count: int = Field(default=30, ge=1, alias="min")
    include: list[str] = Field(default_factory=lambda: ["**/*"])
    exclude: list[str] = Field(default_factory=list)

    @model_validator(mode="after")
    def _validate_patterns(self) -> "ChangedFilesCondition":
        for pattern in (*self.include, *self.exclude):
            drive_absolute = len(pattern) >= 2 and pattern[0].isalpha() and pattern[1] == ":"
            traverses = ".." in pattern.split("/")
            if (
                not pattern
                or pattern.startswith("/")
                or "\\" in pattern
                or drive_absolute
                or traverses
            ):
                raise ValueError(
                    "hook globs must be nonempty project-relative paths using forward slashes"
                )
        return self


class GitCondition(HookModel):
    changed_files: ChangedFilesCondition


class HookCondition(HookModel):
    git: GitCondition


class HookSuggestion(HookModel):
    skill: str = Field(min_length=1)
    reason: str = Field(min_length=1)


class HookRule(HookModel):
    id: str = Field(pattern=r"^[A-Za-z0-9][A-Za-z0-9_-]*$")
    enabled: bool = True
    priority: int = 100
    when: HookCondition
    suggest: HookSuggestion


class HookSettings(HookModel):
    max_suggestions: int = Field(default=3, ge=1, le=20, alias="max")


class HookConfig(HookModel):
    version: int = 1
    settings: HookSettings = Field(default_factory=HookSettings)
    rules: list[HookRule] = Field(default_factory=list)

    @model_validator(mode="after")
    def _unique_rule_ids(self) -> "HookConfig":
        ids = [rule.id for rule in self.rules]
        duplicates = sorted({rule_id for rule_id in ids if ids.count(rule_id) > 1})
        if duplicates:
            raise ValueError(f"duplicate hook rule ids: {', '.join(duplicates)}")
        return self


class HookState(HookModel):
    version: int = 1
    fingerprints: dict[str, str] = Field(default_factory=dict)
