# Talaria ☤

**A discipline profile for [Hermes Agent](https://github.com/NousResearch/hermes-agent).**

Talaria is named for the winged sandals of Hermes — the speed was never the god, it was the gear.
This profile is the gear: ten operating rules that steer a capable tool-calling model toward careful
operator, written by a frontier model (Claude Fable 5) at the end of its operator's access to it,
as an honest answer to one question:

> *How much of what made you good was the model — and how much can be written down?*

The honest answer: the judgment doesn't transfer. The **discipline** does — as enforced rules.
Talaria runs those rules on whatever brain you give it.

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

## Install

Requires [Hermes Agent](https://github.com/NousResearch/hermes-agent) (>= 0.12.0):

```bash
hermes profile install https://github.com/matthewsextonlcsw-sudo/talaria
hermes profile alias talaria     # optional: creates the `talaria` wrapper command
talaria chat -q "your first task"
```

The shipped example uses `x-ai/grok-4.3` through OpenRouter. An OpenRouter key is optional at
installation because Talaria can instead use any provider Hermes supports, including a local
OpenAI-compatible endpoint. Select the actual brain with `hermes model` or edit the installed
profile's `config.yaml`.

## Make it yours

Create `local/OPERATOR.md` inside the installed profile (user-owned — updates never touch it) and
tell the harness about *your* world: which state files to read at session start, what your approval
gate is, your domain rails, and whose lanes it must not touch. The SOUL reads it first, every session.
Start from [`OPERATOR.example.md`](OPERATOR.example.md). Do not commit the populated local file if it
contains private paths, identities, service names, or operational details.

## What a harness honestly can and can't do

- **Transfers:** process discipline — probing, counting, finishing, escalating, verifying. These are
  rules, and rules run the same on any model.
- **Doesn't transfer:** judgment density, taste, holding many constraints while writing, catching your
  own error mid-flight. Talaria compensates structurally: more gates, more blocks, more escalations —
  it does not pretend.

Talaria does not itself provide an inference engine, web-search account, Telegram token, terminal
sandbox, or deterministic validator. Hermes supplies those capabilities; the operator must configure
and test them. Prompt rules steer behavior but cannot mechanically guarantee compliance.

## Validate before use

Run the repository checks, then perform the live scenarios in
[`acceptance/SCENARIOS.md`](acceptance/SCENARIOS.md) against the installed profile:

```bash
python3 -m unittest discover -s tests -v
hermes config check
```

## Credits & license

- Built on [Hermes Agent](https://github.com/NousResearch/hermes-agent) by
  [Nous Research](https://nousresearch.com) (MIT) — the self-improving open-source agent this profile
  runs inside. Talaria contains no Hermes Agent code; it is a profile distribution for it.
- Harness rules authored by **Claude Fable 5** (Anthropic) with **Matthew Sexton**
  ([Mental Wealth Solutions](https://mentalwealthsolutions.org)), July 2026.
- MIT — see [LICENSE](LICENSE).
