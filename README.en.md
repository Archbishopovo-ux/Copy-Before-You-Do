# Copy Before You Do

[简体中文](README.md) | **English**

> **Has anyone done this already?**
>
> **Copy first. Build second.**

**Copy Before You Do (CBD)** is a host-adaptive Agent Skill seed. Before an AI agent begins complex, unfamiliar, expensive, risky, or cross-module work, CBD helps it recover the real goal and local reality, inspect internal and external experience, choose between Adopt, Extend, Compose, Rekreate, and Build, verify the result, and retain what actually changed for the next run.

CBD is designed for Claude Code, Codex, Cursor, Trae, and other compatible Agent Skills hosts.

## Start here

Inspect the installable Skill package:

```bash
npx skills add Archbishopovo-ux/Copy-Before-You-Do --list
```

Then follow [INSTALL.md](INSTALL.md), or give the whole seed folder to your agent with one instruction:

> Read this seed, adapt it to your own host, identity, memory, permissions, and workflow without overwriting working local mechanisms, then use it normally.

That is the intended user experience. You do not need to learn a command system or run a benchmark first. Small and reversible work should stay small. CBD should become part of how the agent works, not an extra ceremony placed in front of every task.

> No standard answer lives here.  
> See what you make of it.

---

## Where It Came From

CBD started as one honest question:

> **Has anyone done this already?**

Look through repositories, documentation, case studies, forums, and your own
past work. Copy what fits. Change what almost fits. Starting from nothing is
rarely the flex people think it is.

CBD did not begin with a master plan drawn in advance. Reference maps, method
breakdowns, Adopt / Extend / Compose / Rekreate / Build, contracts, rerun
inputs, evals, and host adaptation grew because CBD was first turned on itself,
then allowed to grow from what it found and where it failed. CBD came out of
CBD. The full origin is still here:
[CBD Designing Itself](examples/cbd-origin-case-study.en.md).

---

## Current Version: 0.6.5

`0.6.5` teaches CBD to return.

During real work, CBD may notice that a decision cannot be completed until future
evidence exists. It does not interrupt the current task with a new research branch.
Instead, it preserves a lightweight **Automation Root** and re-evaluates it during the
normal distillation boundary.

A root becomes a candidate task only when future evidence is expected to exist, the
future runtime can actually access it, and the result may change action. Durable task
creation still requires user authorization. No meaningful delta means no notification,
and a task should stop when its decision or project ends.

CBD has three representative native automation behaviors:

- **Verified frontier assimilation** learns from implemented or validated changes that
  may alter current methods or decisions
- **Internal forge** revisits the reasons, scale, and applicability of existing rules
- **Reality recheck** revisits a previous recommendation after execution produced
  observable results

The user does not need to learn task-design mechanics. The Agent recognizes repeated,
waiting, expiring, and stage-bound signals, then presents a compact task that can be
approved, edited, or rejected.

See [CBD Automations](CBD-AUTOMATIONS.md) for the operating rules and
[0.6.5 Design Intent](design-intent/0.6.5.md) for the reasoning behind them.

This is a seed. It was never meant to become a uniform.

It leaves behind a chain that can be questioned: what mattered, what was read,
why one path won, what reality did to the decision, what the next pass inherits,
and which future evidence is worth returning for.

Rename the files. Break up the folders. Let the templates disappear into a
project's own memory. Someone will reduce CBD to a quiet heartbeat. If it still
looks exactly like the base package after half a year, something probably got
stuck.

---

## The First Use

```text
a real task already exists
→ CBD that task

no task, but useful MCPs / Skills / tools exist
→ compose and run one low-risk workflow

no useful tool combination, but a durable topic exists
→ search first + compare with current knowledge + distill and write back

nothing useful exists yet and the user does not know what to ask for
→ CBD the Agent setup itself
→ create the smallest useful user understanding, memory home, project home,
  and first workflow
```

Do not begin with a preference questionnaire. Let the user see a real result first.
Only then can they reliably say what felt useful, annoying, intrusive, too passive,
or worth making more proactive.

See [First-Use Adaptation](examples/first-use-adaptation.md) for a compact example.

---

## How Friends Are Used

```text
inspect what the host already has
→ reuse a reliable equivalent when available
→ confirm that a current or repeated capability gap materially affects the task
→ recommend one fitting original project
→ install or authorize it only with the user's permission
→ fill the gap and return to CBD
```

Do not recursively search for more Friends, install a stack to look powerful, or
rename third-party projects as if CBD owned them.

---

## How Automations Grow

```text
a future-return signal appears during current work
→ preserve one root without interrupting execution
→ recheck it during distillation
→ discard it when no future evidence will exist
→ reject a blind task when evidence will be inaccessible
→ propose a candidate only when the result may change action
→ create it after user authorization
→ remain quiet without meaningful change
```

An ordinary closeout should propose at most one new root. Not every repeated behavior
needs automation, and not every unresolved question deserves scheduled rethinking.

See [Automation Roots](examples/automation-roots.md) for compact examples and failure
boundaries.

---

## Evals: 001 through 009

Nine evidence sets live here: comparisons, failures, re-evaluations, and a few
moments where an agent filled every template beautifully while missing the
point.

They do not prove CBD is always right. They do not rank models for you. They
leave the process visible: which inputs changed a decision, which effort only
looked busy, and where a ritual quietly replaced understanding.

Start in [evals/](evals/). Do not only read the conclusion.

---

## Design Intent Must Survive

Every version update must leave one document under [`design-intent/`](design-intent/).
It is not a changelog. It preserves the problem, governing proposition, rejected
alternatives, boundaries, deliberate non-goals, and empirical questions that later
Evals should challenge.

When the implementation changes but its reason survives only in one conversation, the
version is not complete.

---

## Variants Outlive the Base

The best ending for base CBD is that later users can no longer recognize it.

If it grows into a host adaptation, a workflow, a failed eval, or evidence
strong enough to overturn an old claim, bring it back. There is a
[contribution path](CONTRIBUTING.md), and there is room for variants.

---

## Contents

| File | What it is doing here |
| --- | --- |
| `SKILL.md` | The CBD skill itself |
| `CBD-FRIENDS.md` | External MCP / Skill Friends, sources, fit, and boundaries |
| `CBD-AUTOMATIONS.md` | Automation Roots, task judgment, silence, evidence, and permission boundaries |
| `INSTALL.md` / `INSTALL.zh-CN.md` | Installation notes |
| `reference-map-template.md` | Reference map |
| `method-breakdown-template.md` | Method breakdown |
| `contract-template.md` | Reference contract |
| `host-adaptation-template.md` | Host adaptation record |
| `global-local-profile-template.md` | Global distilled-profile template |
| `project-local-profile-template.md` | Project distilled-profile template |
| `evals/` | Experimental material for 001–009 |
| `examples/` | Origin, first-use adaptation, automation roots, and other short cases |
| `design-intent/` | Required design intent for each version update |

Read [INSTALL.md](INSTALL.md) / [INSTALL.zh-CN.md](INSTALL.zh-CN.md).

---

## License

MIT. Take it. Play with it. If you break it, good luck. If you make it better,
leave a mark on the way back.