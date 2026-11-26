# Viber Development Pipeline

> How design drafts become shipped agent skills. This document governs the project's own development — Viber applied to itself.

## The two layers

| Layer | Path | Phase | Nature |
|---|---|---|---|
| Design drafts | `docs/` | [DR] Draft | Provisional. Ideas get written, grilled, refined. Thaw posture applies — nothing here is law. |
| Shipped skills | `skills/` | [IP] In-Progress | Derived product. What users install and agents execute. Lean, imperative, token-efficient. |

The docs are the source of truth for **why**. The skills are the source of truth for **what the agent does**. When they diverge, the pipeline below defines which wins and how to reconcile.

## Stages

### 1. Draft

Write or refine in `docs/`. Use `close-topics` to walk one design area at a time, `grill-me` to stress-test decisions. Open questions stay visible — never silently omit an undecided point.

- One concern per file, at full depth.
- Diagrams live in `docs/diagrams/` as `.mmd` files; docs link to them, never inline mermaid.
- The `docs/index.md` index stays current (standing instruction inside it).

### 2. Settle

A topic closes when the user decides. Record the decision in the doc: what was chosen, what was rejected, why. Mark the section settled (a brief note, not a formal ADR — this project is still [DR]).

Settled content is stable enough to promote. Unsettled content stays in docs and does not leak into skills.

### 3. Promote

Port settled design into `skills/`. This is a **rewrite**, not a copy:

| Docs version | Skills version |
|---|---|
| Exploratory prose, alternatives, rationale | Imperative contracts: do X, then Y, gate on Z |
| Full context for a human designer | Minimal context for an agent executing a task |
| May explain the same concept twice across files | One home per concept; everything else is a link |
| Diagrams illustrate design reasoning | Diagrams show the agent's decision flow |

Promotion checklist:

1. Identify which skill owns the concern (`viber`, `vinit`, `vcompact`, `vflow`, `vfresh`, `adapt`).
2. Write or update the reference file in `skills/<name>/references/`.
3. Update `skills/<name>/SKILL.md` dispatcher if the load-table or mode changed.
4. Update `skills/<name>/assets/` if templates or diagrams changed.
5. Add a back-link in the docs file: "Shipped as `skills/<name>/references/<file>.md`."
6. If the change adds/removes a skill or alters its phase, use `viber add-skill` / `remove-skill` / `set`.

### 4. Verify

Before shipping:

- Every relative link in the changed skill files resolves.
- Frontmatter: `name` matches folder, `description` is single-line ≤ 1024 chars.
- `viber refresh <skill>` succeeds (re-reads frontmatter + content tree).
- No rich imports outside `src/viber/output/display.py`: `rg "^\s*(from rich|import rich)" src/viber/` matched against `output/display.py` returns nothing.
- `viber status` shows expected phase and blocker count.
- No design rationale leaked into skill references (skills tell the agent what to do, not why the design exists).
- No settled decision contradicted by the skill's instructions.

### 5. Ship

From the insource registry root:

```bash
cd F:/Projects/Agent/skills/insource
python manager.py viber
```

This reads `viber.json` (resolved via `../../projects/viber/viber.json`), symlinks every listed skill into all agent roots, and reports relinked/unchanged/failed counts.

After install: verify a symlink resolves (`test -f ~/.qoder/skills/viber/SKILL.md`).

## Sync rules

| Situation | Action |
|---|---|
| Doc changes materially (new decision, altered flow) | Re-promote the affected skill reference. |
| Skill changes (bug fix, wording, new mode) | Add a note in the corresponding doc section. Full doc rewrite only if the design itself changed. |
| Doc and skill contradict | The skill wins for agent behavior (it's what executes). The doc wins for design intent. Reconcile by re-promoting or by updating the doc to reflect the shipped reality. |
| New skill added | `viber add-skill <name> --deck <d> --path <p>`, add doc coverage, run installer. |
| Skill removed | `viber remove-skill <name>`, mark doc section superseded, run installer. |

## What this pipeline is not

- Not a CI/CD system. The agent walks these stages conversationally, using the `viber` CLI for census writes.
- Not a release calendar. Promotion happens when a topic settles, not on a schedule.
- Not a gate against iteration. Drafts can be re-opened (thaw). A shipped skill can be revised. The pipeline describes the flow, not a one-way ratchet.

## The census and telemetry

The agent never hand-edits `viber.json` or `.viber/.data/config.json`. All reads and
writes go through the `viber` CLI
(the `viber` package — run it as `viber <cmd>` or `python -m viber <cmd>`). Setup once: `uv sync` in this
project creates the isolated `.venv` with typer, pydantic and the `viber` console script.

```bash
viber situation                  # phase, step, roster, usage, next, owed decisions — one call
viber config list                # settings chain: value, source layer, default per key
viber config set profile full    # state a preference once; explicit flags still win
viber skill idea-md --content    # content file paths only — what files to read
viber next                      # what to do next, and why
viber lint                      # audit census + docs scaffolds; deck conflicts surface as ASK USER
viber hooks list                # project-local proactive advisory rules
viber use idea-md               # record invocation (AGENTS.md instruction)
viber set idea-md blockers '["awaiting user concept"]'
viber refresh idea-md           # re-read frontmatter from disk
```

Per-project data lives at `.viber/.data/`:

| File | Role |
|---|---|
| `viber.json` | Census: every skill's version, description, content paths, fit, blockers, history |
| `telemetry.db` | SQLite: invocations, outcomes, patterns. Feeds `stats`, `patterns`, smarter `next` |
| `config.json` | Settings: the six chain keys (census, project, profile, format, telemetry, plugins) — see `docs/regime/config.md` |

Two skill fields extend the lifecycle beyond the one-shot step model: `recurring` (a skill meant to
be revisited — `next`/`situation` keep one that was used but never `ok`'d in a cross-step **REVISIT**
pool once it falls out of the current step, so deferred work isn't forgotten), and `notes` (a capped
self-note ledger on the card, written by `viber note --on <skill>` or the global `--note` flag, kept
apart from machine `history`). `viber use a b c` records several invocations at once. Multi-project
data hangs off one census path: `viber init` mints a location-fingerprint `project_id` (stored in the
census) and records id→folder in the user-level `projects.json`; `viber --project <id> <cmd>` resumes
it, `viber project link <id> --to <dir>` re-binds a moved folder, `viber project list` flags stale
links, and `viber now <id> --details` reports location, step, counts and last action.

Each skill's `fit` carries its position in the web of work: `after`, `before` and `with` are lists of
relation objects — `{"skill": "<name>", "hint": "<why this edge exists, one line>",
"long_hint": "<the use-case it covers>"}`. `after` names what should run first, `before` what this
feeds, `with` what pairs naturally. The same text describes the edge from both ends, so a relation is
authored once. `viber next` answers not only *which skill* but *why* — it reads the chosen
skill's `after` edges and states each predecessor's hint; `skill <name>` lists the full relation web,
and `--long` adds the use-case detail.

Lifecycle steps own no skills: each step declares `{step, phase, goal, needs, possible_skills, commands}`
— `needs` states the capabilities the step must accomplish, `possible_skills` is the favorite-deck
pool: deck skills declared as useful candidates for that step, from any deck, and `commands` lists
Viber's own v-commands declared at that step. The installed binding lives skill-side in
`fit.serves: [step names]`: any Skill from any deck can serve any step; vinit fills `serves` per
project as it studies what the user actually has — and fills two long fields per skill while it is at it:
`fit.doing` (what exactly this skill is expected to do in this project) and `fit.why` (why it may be a next
step here). `viber next` and `viber situation` print these as `do:` and `why it exists here`, under a
`POSSIBLE NEXT STEPS` header — a serving skill must never ship a per-project census with them empty.
`set <skill> doing "<text>"` / `set <skill> why "<text>"` keep both writable. A possible candidate not installed is a suggestion
to surface, never a blocker. `step` shows goal + needs, the resolved roster, and remaining candidates;
`next` walks the roster ordered topologically along within-step `after` edges, names the recorded previous
step (`last:`, the newest closed telemetry invocation), then prints each candidate under
`POSSIBLE NEXT STEPS` with *why this might be next* (edge hints + long hints), *why it exists here*
(`fit.why`) and *do* (`fit.doing`); when nothing is unblocked it prints the step's needs and commands
instead — the answer never goes empty while the step has work.

`viber lint` audits the census read-only: schema keys, type/phase enums, dangling
relations and serves, broken skill paths, census-vs-disk version drift, deck-membership mismatches,
candidates missing from the census, unclassified overlaps. It also scans Markdown files under the
project's `docs/` tree and warns when a non-`index.md` file has fewer than five lines, exposing
unfinished scaffolds without treating mapping files as content. It exits 1 on errors or open decisions.
`viber lint --remote` (`-R`) adds the network truth for decks declaring a `remote`: the deck's local clone
HEAD is compared against `origin` HEAD — `remote-differs` (pull + `viber refresh --all` fixes it),
`remote-unreachable` (offline is a skip, not a census failure), and `remote-no-clone` (a declared remote
whose registry is a pointer, not a clone — nothing to check). All three are warnings: they inform, they
never flip the exit code or block a run.
When one skill name is claimed by **two decks** (conflicting versions or sources), lint does NOT pick
a winner — it emits an `ASK USER` finding: the agent must put the choice to the user, then record it
with `set <skill> deck <chosen>`, which rewrites all deck membership lists and logs the decision to
the skill's history. Conflicts are user decisions; the census only surfaces them.

Every skill entry also carries what it *is* and what it's *for*:
- `type` — one of exactly five: `battery` (one skill, several levels/modes over one domain),
  `meta` (its subject is the agent/skill system itself — Viber's own command skills live here),
  `normal` (single-purpose workflow), `hybrid` (a method that also ships execution machinery),
  `otherwise` (cannot be classified — e.g., a skill whose schema is broken or foreign that `vinit`
  met on the web; honest "unknown", never a guessed bucket).
- `use_cases` — concrete situations the skill applies to, across every domain it touches (a skill
  like `mistakes` lists both documentation errors and source-code bug classes). `next` recommendations,
  router guidance and vinit's per-project study read these to judge fit by evidence, not by name.
`set <skill> type <battery|meta|normal|hybrid|otherwise>` and `set <skill> use_cases '["..."]'`
keep both writable through the CLI.

The source project's `viber.json` (at project root) is the master seed, included in the wheel
without maintaining a second authored copy. Read commands resolve to it in this repo when no
per-project census exists. `viber init --skills-root "<installed-skills-folder>"` creates a new
`.viber/.data/viber.json` instead: installed skill paths become absolute realpaths, unavailable
skills retain null paths and blockers, and lint reports those gaps even when blockers exist.
Initialization refuses an existing census and never copies completed project state or history.
The `--census <path>` / `-C` flag always selects a census file, not a directory.

`viber registry --skills-root "<installed-skills-folder>"` exports metadata from every skill in
explicitly supplied roots using safe YAML parsing and nonempty trigger fallbacks. It does not
replace the annotated registry: `/vinit` classifies the exported metadata, records exclusions,
and personalizes the census through existing write commands. Neither shell command changes
AGENTS.md, ignore rules, or memory ledgers.

## Layout

```
projects/viber/
├── README.md          project identity and map
├── PIPELINE.md        this file
├── pyproject.toml     uv/hatchling package definition (console script: viber)
├── viber.json         master seed census (43 skills, decks, lifecycle)
├── src/viber/     the CLI: cli (parsing) · core (rules) · data (IO) · output (shaping)
├── tests/             pytest suites incl. byte-exact seed round-trip parity
├── docs/              design drafts [DR]
│   ├── index.md       global index
│   ├── regime/        how Viber governs a project
│   │   ├── index.md
│   │   ├── lifecycle.md
│   │   ├── router.md
│   │   ├── supervision.md
│   │   ├── structure.md
│   │   ├── memory.md
│   │   ├── config.md
│   │   ├── display.md
│   │   └── limits.md
│   ├── commands/      the v-command specs
│   │   ├── index.md
│   │   ├── init.md
│   │   ├── compact.md
│   │   ├── flow.md
│   │   ├── fresh.md
│   │   └── hooks.md
│   ├── decisions/      durable architecture decision records
│   │   ├── index.md
│   │   └── 001-hooks-architecture.md
│   ├── future/        parked material not yet owned by any spec
│   └── diagrams/      .mmd sources
└── skills/            shipped agent skills [IP]
    ├── viber/         regime dispatcher + references
    ├── vinit/         entry command
    ├── vcompact/      compaction command
    ├── vflow/         flow command
    ├── vfresh/        documentation freshness command
    └── adapt/         gap-filling intermediate
```