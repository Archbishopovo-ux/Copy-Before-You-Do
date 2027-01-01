<p align="center">
  <img src="docs/assets/the-archbishop-logo.svg" alt="The Archbishop Nathaniel" width="360" />
</p>

<h1 align="center">Copy Before You Do</h1>

<p align="center">
  <strong>Has anyone done this already?</strong><br/>
  <strong>Copy first. Then make it yours.</strong>
</p>

<p align="center">
  <strong>English</strong>
  ·
  <a href="README.md">简体中文</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/version-0.6.5-111111?style=flat-square" alt="version 0.6.5" />
  <img src="https://img.shields.io/badge/license-MITNC--1.1-111111?style=flat-square" alt="MITNC-1.1 license" />
  <img src="https://img.shields.io/badge/type-Agent%20Skill%20Seed-111111?style=flat-square" alt="Agent Skill Seed" />
  <img src="https://img.shields.io/badge/adaptation-host--adaptive-111111?style=flat-square" alt="host adaptive" />
</p>

> **Copy Before You Do, or CBD**, is a host-adaptive Agent Skill seed.  
> It helps an Agent recover the real goal and local reality before complex, unfamiliar, risky, expensive, or cross-module work, inspect internal and external prior work, choose between **Adopt / Extend / Compose / Rekreate / Build**, execute and verify, then retain what actually worked for the next run.

## At a glance

| What you want to know | What CBD says |
| --- | --- |
| What is it? | A seed that helps an Agent **reuse existing work before rebuilding from scratch** |
| How do I start? | Install it, then let your Agent **adapt it to its own host** |
| Do I need new commands? | **No.** Keep using your Agent normally |
| Does every task run the full process? | **No.** Small work should stay small; deeper CBD is for harder tasks |
| Is this a standard answer? | **No.** It is a seed, not a uniform; you may compress, replace, retire, or rewrite it |

## Start here

### 1) Inspect what can be installed

```bash
npx skills add Archbishopovo-ux/Copy-Before-You-Do --list
```

### 2) Install it

Use [INSTALL.md](INSTALL.md), or give the whole seed folder to your Agent.

### 3) This one instruction is enough

> Read this seed, adapt it to your own host, identity, memory, permissions, and workflow without overwriting existing mechanisms, then use it normally.

That is the intended use. You do not need to learn a special command set or invent a benchmark just to try it.  
**CBD should not become a ritual placed in front of every task.**

---

## What it actually changes

### Without CBD

- the Agent starts immediately
- it redesigns what could have been reused
- local constraints or prior work are noticed too late
- the result is extra searching, extra rebuilding, extra clarification, and extra rework

### With CBD

The Agent first asks:

1. **What are you actually trying to do?**
2. **What already exists locally?**
3. **Has anyone or any past run already done something close?**
4. **Should this be Adopted, Extended, Composed, Rekreated, or Built?**
5. **What deserves to be inherited by the next run?**

It is not about making the model think longer. It is about:

> **less useless thinking, less useless work, less rework.**

---

## How CBD works

```text
intent lock
→ local reality
→ traceable existing experience
→ locally adapted decision
→ execution
→ verification
→ explicit distillation
→ future-return check
→ profile writeback or authorized automation
→ better next reuse
```

You can read this as a continuous work loop:

- **lock the real target**
- **recover local reality**
- **look for traceable prior work**
- **decide how much to reuse and how much to build**
- **verify in reality**
- **let only meaningful change survive into the next run**

---

## CBD is not these things

- not a ceremony that must fully run every time
- not a “search three sources before touching anything” KPI
- not a fixed prompt pack
- not a demand that every Agent share the same personality
- not anti-originality; it is anti-**unnecessary reinvention**

---

## This is a seed, not a uniform

> No standard answer lives here.  
> See what you make of it.

CBD is public as a seed that can keep changing, not as a frozen final answer. You may:

- rename files
- merge it into native memory systems
- remove pieces already covered by the host
- shrink it into something lighter
- add new validation methods
- overturn old rules with better evidence

If it still looks exactly like the base package after half a year, something probably got stuck.

---

## Supported hosts

The current installation docs directly cover:

- Claude Code
- Codex
- Cursor
- Trae
- Trae CN
- and other Agent Skills-compatible hosts

See:

- [INSTALL.md](INSTALL.md)
- [INSTALL.zh-CN.md](INSTALL.zh-CN.md)

---

## The first use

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

See [First-Use Adaptation](examples/first-use-adaptation.md) for a compact example.

---

## Where it came from

CBD started as one honest question:

> **Has anyone done this already?**

Look through repositories, documentation, case studies, forums, and your own past work. Copy what fits. Change what almost fits. Starting from nothing is rarely the flex people think it is.

CBD did not begin with a master plan drawn in advance. Reference maps, method breakdowns, Adopt / Extend / Compose / Rekreate / Build, contracts, rerun inputs, evals, and host adaptation grew because CBD was first turned on itself, then allowed to grow from what it found and where it failed. CBD came out of CBD. The full origin is still here: [CBD Designing Itself](examples/cbd-origin-case-study.en.md).

---

## Current Version: 0.6.5

`0.6.5` teaches CBD to return.

During real work, CBD may notice that a decision cannot be completed until future evidence exists. It does not interrupt the current task with a new research branch. Instead, it preserves a lightweight **Automation Root** and re-evaluates it during the normal distillation boundary.

A root becomes a candidate task only when future evidence is expected to exist, the future runtime can actually access it, and the result may change action. Durable task creation still requires user authorization. No meaningful delta means no notification, and a task should stop when its decision or project ends.

CBD has three representative native automation behaviors:

- **Verified frontier assimilation** learns from implemented or validated changes that may alter current methods or decisions
- **Internal forge** revisits the reasons, scale, and applicability of existing rules
- **Reality recheck** revisits a previous recommendation after execution produced observable results

The user does not need to learn task-design mechanics. The Agent recognizes repeated, waiting, expiring, and stage-bound signals, then presents a compact task that can be approved, edited, or rejected.

See [CBD Automations](CBD-AUTOMATIONS.md) for the operating rules and [0.6.5 Design Intent](design-intent/0.6.5.md) for the reasoning behind them.

---

## How Friends are used

```text
inspect what the host already has
→ reuse a reliable equivalent when available
→ confirm that a current or repeated capability gap materially affects the task
→ recommend one fitting original project
→ install or authorize it only with the user's permission
→ fill the gap and return to CBD
```

Do not recursively search for more Friends, install a stack to look powerful, or rename third-party projects as if CBD owned them.

---

## How automations grow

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

An ordinary closeout should propose at most one new root. Not every repeated behavior needs automation, and not every unresolved question deserves scheduled rethinking.

See [Automation Roots](examples/automation-roots.md) for compact examples and failure boundaries.

---

## Evals: 001 through 009

Nine evidence sets live here: comparisons, failures, re-evaluations, and a few moments where an agent filled every template beautifully while missing the point.

They do not prove CBD is always right. They do not rank models for you. They leave the process visible: which inputs changed a decision, which effort only looked busy, and where a ritual quietly replaced understanding.

Start in [evals/](evals/). Do not only read the conclusion.

---

## Design intent must survive

Every version update must leave one document under [`design-intent/`](design-intent/). It is not a changelog. It preserves the problem, governing proposition, rejected alternatives, boundaries, deliberate non-goals, and empirical questions that later Evals should challenge.

When the implementation changes but its reason survives only in one conversation, the version is not complete.

---

## Variants should outlive the base

The best ending for base CBD is that later users can no longer recognize it.

If it grows into a host adaptation, a workflow, a failed eval, or evidence strong enough to overturn an old claim, bring it back. There is a [contribution path](CONTRIBUTING.md), and there is room for variants.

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

From this licensing change onward, CBD materials that may be relicensed are offered under the [MIT + No Capture License (MITNC-1.1)](LICENSE). Independent use, modification, redistribution and commercial use remain permitted subject to the conduct-based exclusions, safe harbors, independent-user provisions and reinstatement terms of Section 2. The license text controls.

This is a source-available license, not an OSI-approved open-source license. Rights already granted under the [previous MITNC-1.0-licensed version](https://github.com/Archbishopovo-ux/Copy-Before-You-Do/blob/b1d302e5cda0bdfae2417b9fa518d2c64a22afa2/LICENSE) and the [previous MIT-licensed versions](https://github.com/Archbishopovo-ux/Copy-Before-You-Do/blob/698767c14a0e90a1676998f36d3b9c1e13f119b6/LICENSE) are unaffected; third-party materials retain their respective licenses.
