# Viber — Usage Guide (Pure Mode & Opt-In CLI)

Viber v2 defaults to **`Mode: pure`** (zero CLI required) and supports **`Mode: cli`** as an opt-in workflow when explicit multi-project census or SQLite telemetry is desired.

---

## Part A — Viber Pure Usage (Default, Zero CLI)

In `Mode: pure`, agents orient through files and validate Specialist Lens specs using zero-dependency Node scripts bundled in `skills/viber/scripts/`.

### 1. Daily Agent Loop
1. **Orient:** Read `.viber/session/HANDOFF.md` (+ `.viber/session/ACTIVE.md` if present) and `<docs-root>/index.md`.
2. **Pull narrow context:** Enter only the owning Backbone (`steering-perception/`, `steering-topology/`, thin `steering-tech/`) or Specialist Lens (`pages/`, `analysis/`, `testing/`, …) directory.
3. **Update owners & handoff:** Update spec frontmatter (`state: draft | verified | stale | deprecated`, `uses: [...]`), leave <=2-line pointers in `.viber/settled.md`, and refresh `.viber/session/HANDOFF.md` (<100 lines) before ending.

### 2. Spec Grammar & Blast-Radius Validation (`check_specs.mjs` & `check_orphans.mjs`)

```bash
# Validate YAML frontmatter (state, basis, uses), cross-lens links, and unused _primitives
node skills/viber/scripts/check_specs.mjs <docs-root>
node skills/viber/scripts/check_specs.mjs <docs-root> --strict
node skills/viber/scripts/check_specs.mjs <docs-root> --json

# Compute transitive blast radius before editing a shared primitive
node skills/viber/scripts/check_specs.mjs <docs-root> --blast-radius analysis/_algorithms/guarded-ewma.md

# Verify zero orphan markdown files or broken links in docs
node skills/viber/scripts/check_orphans.mjs <docs-root>
```

---

## Part B — Opt-In Viber CLI Usage (`Mode: cli` Only)

Use these commands **only** when `AGENTS.md` declares `Mode: cli`. (Run via `viber …`, `uv run viber …`, or `python -m viber …`; pass `-C viber.json` when targeting the repo seed.)

### 1. Bootstrap a Project Census

```bash
viber init --skills-root "<installed-skills-folder>"
viber registry --skills-root "<installed-skills-folder>" -f json
viber registry --skills-root "<installed-skills-folder>" -o "skill-metadata.md"
viber lint
```

- `--skills-root` / `-S` is repeatable. `init` writes `.viber/.data/viber.json` and refuses to overwrite an existing census.
- `registry` exports YAML-resolved metadata with nonempty trigger fallbacks; `/vinit` owns classification and `AGENTS.md` updates.

### 2. Daily CLI Loop (`Mode: cli`)

```bash
viber situation            # status, roster, usage, next, owed decisions
viber next                 # unblocked candidates with do:, why:, predecessor hints
viber next -n 3            # cap the candidate list
viber status               # phase, current step, counts
viber use idea-md          # record an active skill run
viber use a b c            # batch: record multiple invocations
viber outcome idea-md ok "IDEA.md settled"
viber note --on agents-md "add REACH fence after Foundation"
viber lint                 # census + docs audit; exit 1 on errors/decisions
viber lint --remote        # compare deck clones against configured GitHub upstreams
viber now                  # active project id, location, step
```

If the CLI fails or is unavailable during a `Mode: cli` session, report the error once and fall back to **Part A (Pure)** without hand-editing `.viber/.data/`.

### 3. Reading, Hooks & Multi-Project

```bash
viber skill idea-md --long           # full card + relation long_hint detail
viber step "Idea & Understanding"    # step goal, needs, ready/blocked roster
viber deck author                    # deck membership and registry metadata
viber list --by type                 # whole roster sorted (--by step|deck|version)
viber hooks list                     # inspect project-local advisory git rules
viber --project <id> next -n 3       # target another tracked project
viber project use <id>               # set default project
viber project link <id> --to <dir>   # re-bind a moved project directory
```

### 4. `fields`, Piping, Display Switches & Config

```bash
viber fields                         # inspect every artifact field, writer, and limit
viber fields -G frontmatter          # filter by family
viber next -f json | jq -r '.candidates[].skill'
viber lint -o report.txt             # plain bytes to file (--no-rich / -nr on stdout)
viber config list                    # chain: flag > env > project > user > default
viber config set profile full
```

Exit codes: `0` success, `1` validation/lint findings or refusals, `2` usage errors or write-cap rejections (`src/viber/models/limits.py`).

### 5. Reference Points

- [README.md](README.md) — project overview, modes, and installation
- [docs/regime/modes.md](docs/regime/modes.md) — `pure` vs `cli` switching
- [docs/regime/spec-grammar.md](docs/regime/spec-grammar.md) — Unified Spec Grammar & Topologies
- [docs/regime/display.md](docs/regime/display.md) · [docs/regime/limits.md](docs/regime/limits.md) · [docs/regime/config.md](docs/regime/config.md)
- `viber fields` — live field and limit reference
