# Talaria ☤

**A discipline and action harness for [Hermes Agent](https://github.com/NousResearch/hermes-agent).**

Talaria is named for the winged sandals of Hermes — the speed was never the god, it was the gear.
This profile is the gear: ten behavioral rules that push a capable tool-using model toward careful senior
operator, written by a frontier model (Claude Fable 5) at the end of its operator's access to it,
as an honest answer to one question:

> *How much of what made you good was the model — and how much can be written down?*

The honest answer: the judgment doesn't transfer. The **discipline** does — as written rules.
Talaria applies those rules to whatever compatible brain you give it.

Talaria does not confuse the brain with the machine. Hermes is the operator, the model reasons,
the inference server runs the model, and tools perform real actions. Talaria's action layer makes
that loop explicit and requires the agent to inspect the result before it claims success.

## The ten rules

| # | Rule | One line |
|---|------|----------|
| D1 | Parallelize | >3 files or >1 subsystem → fan out subagents; never grind serially |
| D2 | Probe before diagnose | no causal claim without tool output you can quote |
| D3 | Counts, never summaries | verify by independent count, not "the log looks fine" |
| D4 | Finish the turn | never end on "next I would…" — do it or block with the reason |
| D5 | One lane per task | adjacent findings become flags, never scope |
| D6 | Nothing ships on one pass | draft → mechanical gates → second read → operator's approval |
| D7 | Judgment valve | strategy/policy/"which is better" → ≤3 options + 1 recommendation, never decide solo |
| D8 | Skeptic pass | before "done": one adversarial re-read trying to refute the work |
| D9 | Grep before relearning | 5 minutes into a bug → search the runbooks first; gotchas are already paid for |
| D10 | State writes are part of the task | completion = verified count + where the artifacts live |

Plus a **verified-or-blocked protocol** (a tally you did not count is a lie; blocking is success,
fabricating is the one unforgivable failure) and **steering words** — single phrases the operator can
say that map straight to rules: `probe it · gate it · one lane · finish it · counts · grep runbook · options`.

## The action layer

Fable's D1–D10 rules remain unchanged. Talaria adds five operating laws:

| # | Law | One line |
|---|-----|----------|
| A1 | Keep the machine map straight | Hermes operates; the model reasons; the server runs it; tools act |
| A2 | Close the action loop | understand → plan → authorize → act → inspect → prove → report |
| A3 | Match permission to consequence | local reversible work may proceed; risky or outward work uses the operator's gate |
| A4 | Make changes recoverable | know the target, failure signal, and recovery path before changing state |
| A5 | Model output is a proposal | validate tools, arguments, targets, and results outside model prose |

The bundled `verified-action-loop` skill turns those laws into a repeatable workflow for terminal,
file, browser, GitHub, messaging, scheduling, and other state-changing tools.

## Install

Requires [Hermes Agent](https://github.com/NousResearch/hermes-agent) (>= 0.12.0):

```bash
hermes profile install https://github.com/matthewsextonlcsw-sudo/talaria
hermes profile alias talaria     # optional: creates the `talaria` wrapper command
talaria -z "your first task"
```

Default brain is `x-ai/grok-4.3` via OpenRouter (`OPENROUTER_API_KEY`). You can swap in another
Hermes-compatible model with adequate context and reliable tool calling in `config.yaml` or with
`hermes model`. Model-agnostic does not mean every model will perform equally well; test the full
action loop before trusting a replacement.

## Make it yours

Create `local/OPERATOR.md` inside the installed profile (user-owned — updates never touch it) and
tell the harness about *your* world: which state files to read at session start, what your approval
gate is, your domain rails, and whose lanes it must not touch. The SOUL reads it first, every session.

Start from the included template:

```bash
mkdir -p ~/.hermes/profiles/talaria/local
cp ~/.hermes/profiles/talaria/templates/OPERATOR.md ~/.hermes/profiles/talaria/local/OPERATOR.md
```

Review the copied file before the first real task. Do not put secrets or private customer content in it.

## Validate a checkout

Talaria ships a zero-dependency package validator and tests:

```bash
python3 scripts/validate_distribution.py
python3 -m unittest discover -s tests -v
```

These checks verify the distribution structure, rule numbering, action-loop skill, owned paths,
operator template, and common secret-file mistakes. They do not prove that a particular model will
obey prompt instructions; end-to-end behavior still needs testing with the actual model and tools.

## What a harness honestly can and can't do

- **Transfers:** process discipline — probing, counting, finishing, escalating, verifying. These are
  explicit instructions that can be tested across models.
- **Doesn't transfer:** judgment density, taste, holding many constraints while writing, catching your
  own error mid-flight. Talaria compensates structurally: more gates, more blocks, more escalations —
  it does not pretend.
- **Cannot guarantee:** that a probabilistic model obeys every instruction every time. The validator
  checks the package; the action skill structures execution; only runtime tests measure behavior.

## Credits & license

- Built on [Hermes Agent](https://github.com/NousResearch/hermes-agent) by
  [Nous Research](https://nousresearch.com) (MIT) — the self-improving open-source agent this profile
  runs inside. Talaria contains no Hermes Agent code; it is a profile distribution for it.
- D1–D10 discipline rules authored by **Claude Fable 5** (Anthropic) with **Matthew Sexton**
  ([Mental Wealth Solutions](https://mentalwealthsolutions.org)), July 2026.
- A1–A5 action layer, verified-action-loop skill, operator template, and package checks added by
  **OpenAI Codex** with Matthew Sexton, July 2026.
- MIT — see [LICENSE](LICENSE).
