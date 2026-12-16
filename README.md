# Viber v2

**Viber organizes project knowledge around your code without controlling the code or forcing mechanical bookkeeping.**

Viber v2 separates **knowledge discipline** (`Mode: pure`, default) from **opt-in CLI census tracking** (`Mode: cli`). Projects adopt a **Three-Layer Architecture**—a zero-CLI Umbrella (`viber`), a Thin Split Backbone (`steering-perception`, `steering-topology`, thin `steering-tech`), and deep Specialist Lenses (`pages`, `analysis`, `testing`, extensible)—governed by one **Unified Spec Grammar**, **Two-Layer Memory Separation**, and **Outcome-Driven Lifecycle** workflows.

> Full Viber v1.0.0 is preserved intact on git branch `v1-archive` (tag `v1.0-archive`).

---

## Install the skills (skills.sh)

The six Viber skills (`viber`, `vinit`, `vcompact`, `vflow`, `vfresh`, `adapt`) are a standard `SKILL.md` suite installable via [skills.sh](https://skills.sh) (Node.js ≥ 22.20):

```bash
# from your project folder — interactive pick of skills and agents
npx skills add alaamer12/viber

# specific skill only
npx skills add alaamer12/viber --skill viber

# skip installing, just run one skill as a prompt
npx skills use alaamer12/viber@viber
```

Then run `/vinit` in your project to choose `Mode` (`pure` default | `cli`) and `Topology` (`project-driven` default | `feature-driven`), seed `.viber/session/`, and write `## Viber` into `AGENTS.md`.

When maintaining the author's linked development deck from source:
`cd F:/Projects/Agent/skills/insource && python manager.py viber` symlinks the Viber skill set into all configured agent roots.

---

## Two Modes: Pure (Default) vs. CLI (Opt-In)

| Aspect | `Mode: pure` *(Default)* | `Mode: cli` *(Opt-In)* |
|---|---|---|
| **Setup & Overhead** | `viber` skill + `.viber/` + `AGENTS.md` only. Zero CLI ceremony. | Adds `viber` CLI (`viber.json`, `telemetry.db`, hooks). |
| **Session Continuity** | `.viber/session/HANDOFF.md` & `ACTIVE.md` (<100 lines). | Same `.viber/session/` + `viber situation` / `next`. |
| **Project Ledger** | Thin pointers in `.viber/{memory,settled,learnt}.md`. | Same ledgers + `viber use` / `outcome` / `note`. |
| **Spec Validation** | Zero-dep `check_specs.mjs` + `check_orphans.mjs`. | Same Node validators + `viber lint`. |
| **Reversibility** | Two-Way Door: flip `Mode: pure` ↔ `Mode: cli` in `AGENTS.md`. | Same. |

---

## Three-Layer Architecture & Spec Grammar

1. **Umbrella (`viber`):** Root map (`docs/index.md`), Topology Mode (`project-driven` vs `feature-driven` + `docs/_shared/<lens>/` Promotion Law), Spec Grammar (`docs/regime/spec-grammar.md`), and Two-Layer Memory (`docs/regime/memory.md`).
2. **Thin Split Backbone (`steering-*`):**
   - `steering-perception` — product, domain concepts, capabilities, policies.
   - `steering-topology` — repo layout, architectural tiers, doc topology (derived from `topology`).
   - `steering-tech` *(thin)* — stack, runtime doctrine, playbooks only; obeys the **Graduation Rule** (graduated lens domains leave only a 1-line pointer).
3. **Specialist Lenses (`pages`, `analysis`, `testing`, …):** Deep domain specs sharing one **Unified Spec Grammar**:
   - `_context.md` with epistemic basis (`observed | probed | stated | not found`)
   - Abstraction–Concrete `_<primitive>/` single owners
   - YAML frontmatter (`name`, `lens`, `state`, `basis`, `scope`, `uses`) supporting cross-lens blast-radius queries
   - Derived `index.md` + dual-use checklist

### Zero-Dependency Validation (`Mode: pure` & `Mode: cli`)

```bash
node skills/viber/scripts/check_specs.mjs <docs-root> --strict
node skills/viber/scripts/check_specs.mjs <docs-root> --blast-radius analysis/_algorithms/ewma.md
node skills/viber/scripts/check_orphans.mjs <docs-root>
```

---

## Optional CLI Package (`Mode: cli`)

The optional census CLI (`viber`, typer + pydantic, strict mypy) remains available for teams wanting explicit multi-project census and SQLite telemetry:

```bash
git clone https://github.com/alaamer12/viber && cd viber
uv sync
uv run viber status        # phase, current step, counts
```

Daily usage for both Pure validators and opt-in CLI commands lives in **[USAGE.md](USAGE.md)**.

---

## Where to start reading

| You want to… | Go to |
|---|---|
| Use Pure validators or opt-in CLI commands | [USAGE.md](USAGE.md) |
| Understand Pure vs. CLI modes | [docs/regime/modes.md](docs/regime/modes.md) |
| Understand the Unified Spec Grammar & Topologies | [docs/regime/spec-grammar.md](docs/regime/spec-grammar.md) |
| Understand Two-Layer Memory Separation | [docs/regime/memory.md](docs/regime/memory.md) |
| Understand the outcome-driven lifecycle | [docs/regime/lifecycle.md](docs/regime/lifecycle.md) |
| See how Passive Pure vs CLI routing works | [docs/regime/router.md](docs/regime/router.md) |
| Understand the supervision umbrella & project layout | [docs/regime/supervision.md](docs/regime/supervision.md) · [docs/regime/structure.md](docs/regime/structure.md) |
| Read ADR 002 (Viber v2 rationale & Kabrha/Snduk evidence) | [docs/decisions/002-viber-v2-pure-and-specialist-lenses.md](docs/decisions/002-viber-v2-pure-and-specialist-lenses.md) |
| Read command specs (`init` / `compact` / `flow` / `fresh` / `hooks`) | [docs/commands/index.md](docs/commands/index.md) |
| See what agents execute | [skills/](skills/) (`viber`, `vinit`, `vcompact`, `vflow`, `vfresh`, `adapt`) |
| Understand draft → skill workflow | [PIPELINE.md](PIPELINE.md) |
| Browse all design docs | [docs/index.md](docs/index.md) |

---

## Structure

```text
viber/
├── docs/           design specs & ADRs (regime/, commands/, decisions/, bugs/, diagrams/)
├── skills/         shipped v2.0.0 agent skills (viber, vinit, vcompact, vflow, vfresh, adapt)
├── src/viber/      optional census CLI package (Mode: cli)
├── tests/          pytest suites incl. byte-exact seed parity and doc tripwires
├── viber.json      master seed census (Mode: cli)
├── pyproject.toml  uv-managed package definition
├── USAGE.md        Pure mode validators + CLI mode commands
└── PIPELINE.md     draft → settle → promote → verify → ship workflow
```
