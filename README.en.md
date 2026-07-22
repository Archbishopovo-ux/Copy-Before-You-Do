# Copy Before You Do

> CBD, short for Copy Before You Do.  
> In plain language: **copy first, then make it yours.**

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

## Current Version: 0.6.4

`0.6.4` adds **CBD Friends**: a small set of external capabilities that strongly
complement CBD without being absorbed into the method.

CBD does not copy these projects into the repository or pretend they are native
modules. It first reuses an equivalent capability already available in the host.
Only when a real gap remains does it recommend the original project, and any
installation or durable access still requires user authorization. Once the gap
is filled, control returns to CBD.

MCP is the preferred shape because it usually contributes one bounded capability,
such as search, memory, documentation, repository access, or browser verification,
without putting a second methodology in the driver's seat. Skills remain rare,
interaction-shaped exceptions.

The first reviewed Friends include:

- Search MCP tiers: AnySearch for a lightweight free entry; OneSearch for Chinese
  and multi-provider discovery; SearXNG for long-term self-hosting; Exa, Tavily,
  Zhipu, and Bocha for serious research when the task justifies them
- Basic Memory for persistent knowledge and memory
- Context7 for current, version-specific technical documentation
- GitHub MCP Server for repositories, issues, pull requests, and project work
- Playwright MCP for real browser interaction and verification
- Pi Grill Me as a special Skill-shaped exception for deep intent clarification on
  unusually large tasks

Search Friends are not installed as a stack by default. Reuse host-native search
first, then choose the cheapest sufficient route. Escalate to paid deep search,
extraction, or crawling only when lighter routes leave a decision-changing evidence
gap or the user explicitly requests serious research.

See [CBD Friends](CBD-FRIENDS.md) for sources, fit, and boundaries.

This is a seed. It was never meant to become a uniform.

It leaves behind a chain that can be questioned: what mattered, what was read,
why one path won, what reality did to the decision, and what the next pass
inherits.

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

## Evals: 001 through 009

Nine evidence sets live here: comparisons, failures, re-evaluations, and a few
moments where an agent filled every template beautifully while missing the
point.

They do not prove CBD is always right. They do not rank models for you. They
leave the process visible: which inputs changed a decision, which effort only
looked busy, and where a ritual quietly replaced understanding.

Start in [evals/](evals/). Do not only read the conclusion.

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
| `INSTALL.md` / `INSTALL.zh-CN.md` | Installation notes |
| `reference-map-template.md` | Reference map |
| `method-breakdown-template.md` | Method breakdown |
| `contract-template.md` | Reference contract |
| `host-adaptation-template.md` | Host adaptation record |
| `global-local-profile-template.md` | Global distilled-profile template |
| `project-local-profile-template.md` | Project distilled-profile template |
| `evals/` | Experimental material for 001–009 |
| `examples/` | Origin, first-use adaptation, and other short cases |

Read [INSTALL.md](INSTALL.md) / [INSTALL.zh-CN.md](INSTALL.zh-CN.md).

---

## License

MIT. Take it. Play with it. If you break it, good luck. If you make it better,
leave a mark on the way back.
