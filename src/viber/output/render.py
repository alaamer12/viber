"""Compact plain-text renderers: information-dense, section-grouped, no box-drawing.

Payload contract: core builds one dict per command whose top-level keys match the
field registry for that command; the renderer emits only selected keys, in registry
order, grouped under section titles. Values are plain JSON-ready types.
"""

from collections.abc import Callable
from typing import Any, Final

from viber.output.display import plain_table_lines
from viber.output.fields import specs_for

Renderer = Callable[[dict[str, Any], list[str]], str]

# the one plain table formatter lives in the display layer; keep render's
# historical (rows, columns) order for its ten call sites
def _table(rows: list[list[Any]], columns: list[str]) -> list[str]:
    return plain_table_lines(columns, rows)


def _selected(selection: list[str], key: str) -> bool:
    return key in selection


def _relation_lines(rels: list[dict[str, Any]], kind: str, long_hints: bool) -> list[str]:
    lines: list[str] = []
    for rel in rels:
        line = f"[{kind}] {rel['skill']}"
        if rel.get("hint"):
            line += f" — {rel['hint']}"
        lines.append(line)
        if long_hints and rel.get("long_hint"):
            lines.append(f"    {rel['long_hint']}")
    return lines


def render_skill(p: dict[str, Any], sel: list[str]) -> str:
    lines: list[str] = []
    ident = [
        f"{k}: {p.get(k, '-') if p.get(k) is not None else '-'}"
        for k in ("skill", "version", "type", "deck", "path", "owned", "step")
        if _selected(sel, k)
    ]
    lines += ident
    if _selected(sel, "description") and p.get("description"):
        lines += ["", "description", str(p["description"])]
    if _selected(sel, "use_cases") and p.get("use_cases"):
        lines += ["", "use-cases"] + [f"- {u}" for u in p["use_cases"]]
    fit = p.get("fit") or {}
    if _selected(sel, "fit"):
        for k in ("role", "when", "doing", "why", "serves", "produces", "consumes", "blockers"):
            if fit.get(k):
                val = ", ".join(fit[k]) if isinstance(fit[k], list) else str(fit[k])
                lines.append(f"fit.{k}: {val}")
        if not any(fit.get(k) for k in ("after", "before", "with")):
            pass
        else:
            lines.append("")
            lines.append("relations")
            long_hints = _selected(sel, "long_hints")
            for kind in ("after", "before", "with"):
                lines += _relation_lines(fit.get(kind, []), kind, long_hints)
    content = p.get("content") or {}
    if _selected(sel, "content") and content:
        files = (
            [content.get("entry", "SKILL.md")]
            + content.get("references", [])
            + content.get("assets", [])
            + content.get("examples", [])
        )
        lines += ["", "content"] + [f"- {f}" for f in files]
    history = p.get("history") or []
    if _selected(sel, "history") and history:
        lines += ["", "history"] + [f"- {h.get('date', '?')} {h.get('event', '')}" for h in history]
    notes = p.get("notes") or []
    if _selected(sel, "notes") and notes:
        lines += ["", "notes"] + [
            f"- {n.get('date', '?')} [{n.get('context', '?')}] {n.get('text', '')}" for n in notes
        ]
    return "\n".join(lines)


def render_step(p: dict[str, Any], sel: list[str]) -> str:
    head = f"{p['step']}" + (f" [{p.get('phase') or 'any'}]" if _selected(sel, "phase") else "")
    lines = [head, ""]
    rows = [[r["name"], r["version"], r["status"]] for r in p.get("roster", [])]
    lines += _table(rows, ["Skill", "Version", "Status"])
    if _selected(sel, "goal") and p.get("goal"):
        lines += ["", f"goal: {p['goal']}"]
    if _selected(sel, "needs") and p.get("needs"):
        lines += ["", "needs"] + [f"- {n}" for n in p["needs"]]
    if _selected(sel, "possible_skills") and p.get("uninstalled_candidates"):
        lines += ["", "candidates (not installed — suggest to user)"] + [
            f"- {c}" for c in p["uninstalled_candidates"]
        ]
    return "\n".join(lines)


def render_next(p: dict[str, Any], sel: list[str]) -> str:
    header = "POSSIBLE NEXT STEPS"
    if _selected(sel, "step") and p.get("step"):
        header += f" (step: {p['step']})"
    lines: list[str] = [header, ""]
    if _selected(sel, "previous"):
        prev = p.get("previous")
        if prev:
            step_note = f" (step {prev['step']})" if prev.get("step") else ""
            lines.append(f"last: {prev['skill']} — {prev['outcome']} at {prev['ts']}{step_note}")
        else:
            lines.append("last: (no previous step recorded)")
        lines.append("")
    show_reasons = _selected(sel, "reasons")
    show_suggestion = _selected(sel, "suggestion")
    candidates = p.get("candidates", [])
    if candidates:
        for i, c in enumerate(candidates, start=1):
            head = f"next: {c['skill']} ({i} of {len(candidates)} unblocked)"
            if _selected(sel, "step"):
                head += f" — step {p.get('step')}"
            lines.append(head)
            lines.append("")
            if show_reasons:
                lines.append("why this might be next:")
                longs = c.get("reason_long", [])
                for j, reason in enumerate(c.get("reasons", [])):
                    lines.append(f"  - {reason}")
                    if j < len(longs) and longs[j]:
                        lines.append(f"      {longs[j]}")
            if c.get("why"):
                lines.append(f"why it exists here: {c['why']}")
            if c.get("todo"):
                lines.append(f"do: {c['todo']}")
            if show_suggestion and c.get("suggestion"):
                lines.append(f"suggestion: {c['suggestion']}")
            lines.append(f"consumes: {', '.join(c.get('consumes', [])) or '-'}")
            lines.append("")
    else:
        lines.append("(no unblocked skill — what this step needs does not wait for one)")
        if _selected(sel, "needs") and p.get("needs"):
            lines += ["", "needs still open:"] + [f"- {n}" for n in p["needs"]]
        if _selected(sel, "commands") and p.get("commands"):
            lines += ["", "v-commands callable now (slash skills): " + ", ".join(p["commands"])]
        lines.append("")
    if _selected(sel, "blocked") and p.get("blocked"):
        lines += ["blocked:"] + [f"- {b['skill']}: {b['blockers']}" for b in p["blocked"]]
    if _selected(sel, "revisit") and p.get("revisit"):
        lines += ["", "REVISIT (recurring, not yet ok)"]
        lines += [f"- {r['skill']}: {r['reason']}" for r in p["revisit"]]
    return "\n".join(lines).rstrip("\n")


def render_deck(p: dict[str, Any], sel: list[str]) -> str:
    if _selected(sel, "decks") and "decks" in p:
        rows = [
            [d["name"], d["mutability"], str(d["skills_count"]), d["registry"]] for d in p["decks"]
        ]
        return "\n".join(_table(rows, ["Deck", "Mutability", "Skills", "Registry"]))
    lines = [f"deck: {p.get('deck', '')}"]
    for k in ("name", "description", "mutability", "registry", "remote"):
        if _selected(sel, k) and p.get(k) not in (None, ""):
            lines.append(f"{k}: {p[k]}")
    if _selected(sel, "skills_count"):
        lines.append(f"skills: {p.get('skills_count', 0)}")
    if _selected(sel, "skills") and p.get("skills"):
        lines += [""] + [f"- {s}" for s in p["skills"]]
    return "\n".join(lines)


def render_status(p: dict[str, Any], sel: list[str]) -> str:
    lines = []
    for k, label in (
        ("phase", "phase"),
        ("step", "step"),
        ("total", "skills"),
        ("blocked", "blocked"),
        ("unclassified", "unclassified"),
    ):
        if _selected(sel, k):
            lines.append(f"{label}: {p.get(k, '-')}")
    return "\n".join(lines)


def render_situation(p: dict[str, Any], sel: list[str]) -> str:
    lines = [f"phase: {p.get('phase', '-')}", f"step: {p.get('step', '-')}"]
    if _selected(sel, "total"):
        bits = [f"skills: {p.get('total', 0)}", f"blocked: {p.get('blocked', 0)}"]
        if _selected(sel, "unclassified"):
            bits.append(f"unclassified: {p.get('unclassified', 0)}")
        lines.append(" · ".join(bits))
    if _selected(sel, "previous"):
        prev = p.get("previous")
        if prev:
            lines.append(f"last: {prev['skill']} — {prev['outcome']} at {prev['ts']}")
        else:
            lines.append("last: (no previous step recorded)")
    if _selected(sel, "roster") and p.get("roster"):
        rows = [[r["name"], r["version"], r["status"]] for r in p["roster"]]
        lines += ["", "step roster"] + _table(rows, ["Skill", "Version", "Status"])
    if _selected(sel, "usage"):
        usage = p.get("usage") or {}
        lines += ["", "usage"]
        if not usage.get("present"):
            lines.append("(no telemetry yet)")
        elif not usage.get("rows"):
            lines.append("(nothing recorded yet)")
        else:
            rows = [
                [
                    str(r["skill"]),
                    str(r["count"]),
                    str(r["lastUsed"] or "-"),
                    str(r["ok"]),
                    str(r["fail"]),
                ]
                for r in usage["rows"]
            ]
            lines += _table(rows, ["Skill", "Uses", "Last Used", "OK", "Fail"])
    if _selected(sel, "next"):
        nxt = p.get("next")
        lines += ["", "POSSIBLE NEXT STEP"]
        if nxt is None:
            lines.append("(no unblocked skill — this step's needs stand on their own)")
            if _selected(sel, "needs") and p.get("needs"):
                lines += [f"- {n}" for n in p["needs"]]
        else:
            lines.append(f"next: {nxt['skill']}")
            longs = nxt.get("reason_long", [])
            for j, r in enumerate(nxt.get("reasons", [])):
                lines.append(f"  - {r}")
                if j < len(longs) and longs[j]:
                    lines.append(f"      {longs[j]}")
            if nxt.get("why"):
                lines.append(f"why it exists here: {nxt['why']}")
            if nxt.get("todo"):
                lines.append(f"do: {nxt['todo']}")
    if _selected(sel, "revisit") and p.get("revisit"):
        lines += ["", "REVISIT (recurring, not yet ok)"]
        lines += [f"- {r['skill']}: {r['reason']}" for r in p["revisit"]]
    if _selected(sel, "open"):
        open_items = p.get("open") or []
        lines += ["", "open decisions"]
        lines += [f"ASK USER — {q}" for q in open_items] if open_items else ["(none)"]
    return "\n".join(lines)


def render_list(p: dict[str, Any], sel: list[str]) -> str:
    rows = p.get("skills", [])
    if p.get("brief"):
        table = [[r["name"], r["version"]] for r in rows]
        return "\n".join(_table(table, ["Skill", "Version"]))
    table = [
        [
            r["name"],
            r["version"],
            r.get("type", "-"),
            r["deck"],
            r["step"],
            "owned" if r.get("owned") else "",
        ]
        for r in rows
    ]
    return "\n".join(_table(table, ["Skill", "Version", "Type", "Deck", "Step", "Owned"]))


def render_stats(p: dict[str, Any], sel: list[str]) -> str:
    if not p.get("present", True):
        return "no telemetry data yet"
    if "skill" in p:
        return (
            "\n".join(f"{k}: {v}" for k, v in p["rows"].items())
            if isinstance(p.get("rows"), dict)
            else "\n".join(f"{k}: {v}" for k, v in p.items() if k not in ("present",))
        )
    table = [
        [str(r["skill"]), str(r["count"]), str(r["lastUsed"] or "-"), str(r["ok"]), str(r["fail"])]
        for r in p.get("rows", [])
    ]
    return "\n".join(_table(table, ["Skill", "Uses", "Last Used", "OK", "Fail"]))


def render_patterns(p: dict[str, Any], sel: list[str]) -> str:
    if not p.get("present", True):
        return "no telemetry data yet"
    table = [[r["sequence"], str(r["count"])] for r in p.get("rows", [])]
    return "\n".join(_table(table, ["Sequence", "Count"]))


def render_fields(p: dict[str, Any], sel: list[str]) -> str:
    detail = p.get("detail")
    if detail is not None:
        return "\n".join(f"{k}: {v}" for k, v in detail.items())
    if "fields" not in p and p.get("groups"):
        table = [[r["group"], str(r["fields"])] for r in p["groups"]]
        return "\n".join(_table(table, ["Group", "Fields"]))
    table = [
        [r["field"], r["type"], "yes" if r["required"] else "no", r["limit"], r["meaning"]]
        for r in p.get("fields", [])
    ]
    lines: list[str] = []
    flt = p.get("filter")
    if flt:
        bits = " ".join(f"{k}={v}" for k, v in flt.items() if v)
        if _selected(sel, "count"):
            lines.append(f"fields {bits} — {p.get('count', 0)} of {p.get('total', 0)}")
        else:
            lines.append(f"fields {bits}")
    lines += _table(table, ["Field", "Type", "Req", "Limit", "Meaning"])
    return "\n".join(lines)


def render_config(p: dict[str, Any], sel: list[str]) -> str:
    if "keys" in p:
        rows = [
            [k["key"], str(k["value"]), k["source"], str(k["default"])] for k in p["keys"]
        ]
        return "\n".join(_table(rows, ["Key", "Value", "Source", "Default"]))
    if "project" in p and "key" not in p:
        lines = [f"project: {p['project']}", f"user: {p['user']}"]
        if _selected(sel, "plugin_dirs") and p.get("plugin_dirs"):
            lines += ["", "plugin dirs (loading gated by the 'plugins' key, default off)"]
            lines += [f"- {d}" for d in p["plugin_dirs"]]
        return "\n".join(lines)
    lines = [f"{p['key']}: {p['value']}"]
    if _selected(sel, "source"):
        lines.append(f"source: {p.get('source', '-')}")
    if _selected(sel, "default"):
        lines.append(f"default: {p.get('default', '-')}")
    return "\n".join(lines)


def render_lint(p: dict[str, Any], sel: list[str]) -> str:
    lines: list[str] = []
    findings = p.get("findings", [])
    for sev in ("error", "warning", "question"):
        group = [f for f in findings if f["severity"] == sev]
        if not group:
            continue
        lines += [sev + "s" if sev != "question" else "decisions for the user", ""]
        for f in group:
            prefix = "ASK USER — " if sev == "question" else ""
            lines.append(
                f"  {f['check']} {f['subject']}: " + prefix + (f.get("question") or f["detail"])
            )
        lines.append("")
    if not lines:
        lines = ["census consistent — no findings"]
    if _selected(sel, "summary"):
        s = p.get("summary", {})
        lines.append(
            f"lint: {s.get('errors', 0)} errors, {s.get('warnings', 0)} warnings, "
            f"{s.get('questions', 0)} decisions"
        )
    return "\n".join(lines).rstrip("\n")


def render_write_ack(p: dict[str, Any], sel: list[str]) -> str:
    lines = [f"ok: {p['message']}"]
    if p.get("show"):
        lines.append("")
        lines.append(render_skill(p["show"], ["skill", "version", "type", "deck", "step"]))
    return "\n".join(lines)


def render_ack(p: dict[str, Any], sel: list[str]) -> str:
    return f"ok: {p['message']}"


def render_drift(p: dict[str, Any], sel: list[str]) -> str:
    table = [[d["name"], d["census_version"], d["disk_version"]] for d in p.get("drift", [])]
    return "\n".join(_table(table, ["Skill", "Census", "Disk"]))


def render_init(p: dict[str, Any], sel: list[str]) -> str:
    lines = ["CENSUS INITIALIZATION"]
    for key in ("census", "created", "resolved"):
        if key in sel:
            lines.append(f"{key}: {p[key]}")
    lines.append(render_lint(p, sel))
    return "\n".join(lines)


def render_registry(p: dict[str, Any], sel: list[str]) -> str:
    from html import escape

    def cell(value: Any) -> str:
        text = " ".join(str(value or "untagged").split())
        return escape(text, quote=False).replace("|", "&#124;")

    lines = ["# SKILL METADATA"]
    if "skills" in sel:
        lines += ["", "| Skill | Purpose | When to use | Source | Viber |", "|---|---|---|---|---|"]
        for skill in p["skills"]:
            keys = ("name", "description", "when_to_use", "source", "viber")
            values = [skill[key] for key in keys]
            lines.append("| " + " | ".join(cell(value) for value in values) + " |")
    if "conflicts" in sel and p["conflicts"]:
        lines += ["", "## SOURCE CONFLICTS — ASK USER"]
        for conflict in p["conflicts"]:
            sources = "; ".join(map(cell, conflict["sources"]))
            lines.append(f"- {cell(conflict['name'])}: {sources}")
    return "\n".join(lines)


def render_project(p: dict[str, Any], sel: list[str]) -> str:
    if p.get("kind") == "list":
        rows = [[r["id"], r["name"], r["dir"], r["last_used"], r["link"]] for r in p["rows"]]
        return "\n".join(
            _table(rows, ["Id", "Name", "Location", "Last used", "Link"])
        )
    lines = [f"id: {p.get('id', '-')}"]
    for key, label in (("name", "name"), ("dir", "location"), ("source", "selected by")):
        if _selected(sel, key) and p.get(key) not in (None, "-"):
            lines.append(f"{label}: {p[key]}")
    lines.append(f"phase: {p.get('phase', '-')}  step: {p.get('step', '-')}")
    if "skills" in p:
        lines.append(
            f"skills: {p['skills']}  blocked: {p['blocked']}  unclassified: {p['unclassified']}  "
            f"recurring pending: {p['recurring_pending']}  decks: {p['decks']}"
        )
        lines.append(f"last action: {p['last_action']}")
    if _selected(sel, "census") and p.get("census"):
        lines.append(f"census: {p['census']}")
    if p.get("stored_id_differs"):
        lines.append(
            f"note: committed project_id {p['stored_id_differs']} != location id — the folder wins"
        )
    if not p.get("present", True):
        lines.append("(no census found at this location)")
    return "\n".join(lines)


def render_hooks_command(payload: dict[str, Any], sel: list[str]) -> str:
    lines: list[str] = []
    if _selected(sel, "path") and payload.get("path"):
        lines.append(f"hooks: {payload['path']}")
    if _selected(sel, "settings") and "settings" in payload:
        lines.append(f"max suggestions: {payload['settings'].get('max', 3)}")
    if _selected(sel, "rules"):
        for rule in payload.get("rules", []):
            condition = rule["when"]["git"]["changed_files"]
            status = "enabled" if rule.get("enabled", True) else "disabled"
            lines.append(
                f"- {rule['id']} [{status}] priority {rule.get('priority', 100)}: "
                f"/{rule['suggest']['skill']} when changed files >= {condition.get('min', 30)}"
            )
            lines.append(
                f"  include: {', '.join(condition.get('include', [])) or '(all)'}; "
                f"exclude: {', '.join(condition.get('exclude', [])) or '(none)'}"
            )
            lines.append(f"  reason: {rule['suggest']['reason']}")
    if "tested" in payload:
        lines.append(f"tested: {payload['tested']}")
        advisory = render_hooks({"hooks": payload}, [*sel, "hooks"])
        if advisory:
            lines.extend(["", advisory])
    elif payload.get("warnings"):
        lines.extend(["", *[f"warning: {warning}" for warning in payload["warnings"]]])
    return "\n".join(lines) or "(no hook rules)"


def render_hooks(payload: dict[str, Any], sel: list[str]) -> str:
    if not _selected(sel, "hooks"):
        return ""
    hooks = payload.get("hooks")
    if not isinstance(hooks, dict):
        return ""
    lines: list[str] = []
    suggestions = hooks.get("suggestions") or []
    if suggestions:
        lines.append("HOOK SUGGESTIONS")
        for suggestion in suggestions:
            lines.append(f"- /{suggestion['skill']}: {suggestion['reason']}")
            for evidence in suggestion.get("evidence", []):
                paths = ", ".join(evidence.get("paths", []))
                suffix = " …" if evidence.get("truncated") else ""
                lines.append(
                    f"  {evidence['rule_id']}: {evidence['changed_files']} changed files "
                    f"(threshold {evidence['threshold']}) — {paths}{suffix}"
                )
    warnings = hooks.get("warnings") or []
    if warnings:
        if lines:
            lines.append("")
        lines.append("HOOK WARNINGS")
        lines.extend(f"- {warning}" for warning in warnings)
    return "\n".join(lines)


RENDERERS: Final[dict[str, Renderer]] = {
    "init": render_init,
    "registry": render_registry,
    "skill": render_skill,
    "step": render_step,
    "next": render_next,
    "deck": render_deck,
    "status": render_status,
    "situation": render_situation,
    "list": render_list,
    "stats": render_stats,
    "patterns": render_patterns,
    "lint": render_lint,
    "config": render_config,
    "fields": render_fields,
    "project": render_project,
    "hooks": render_hooks_command,
    "ack": render_ack,
    "ack-show": render_write_ack,
    "drift": render_drift,
}


def render_text(command: str, payload: dict[str, Any], selection: list[str]) -> str:
    renderer = RENDERERS[command]
    text = renderer(payload, selection)
    hooks = render_hooks(payload, selection)
    return f"{text}\n\n{hooks}" if hooks else text


def registry_order(command: str) -> list[str]:
    return [s.key for s in specs_for(command)]
