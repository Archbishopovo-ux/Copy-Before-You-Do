---
name: copy-before-you-do
description: >-
  Use CBD (Copy Before You Do) before meaningful execution to lock the user's actual
  goal, recover local reality, complete a proactive first-use adaptation, search and
  open traceable external references, reuse existing internal and external experience,
  use bounded external Friends when a clear capability gap exists, execute and verify,
  distill what changed, and make the next run inherit cleaner knowledge. Trigger for
  explicit CBD, research, comparison, architecture, implementation-route,
  product-direction, tool-selection, complex, risky, unfamiliar, expensive,
  irreversible, or cross-module work, and for phrases such as 先搜再动手, 有人做过吗,
  先调研, 抄方案, 再 CBD 一下, 轻 CBD, research first, copy before,
  existing solutions, and ground before build.
license: MIT
compatibility: >-
  Compatible with Agent Skills hosts. Install into the host's native Skills
  directory; see INSTALL.md for current Claude Code, Codex, Cursor, Trae, and
  Trae CN locations.
metadata:
  version: "0.6.4"
  repository: "https://github.com/Archbishopovo-ux/Copy-Before-You-Do"
---

# Copy Before You Do 0.6.4

> CBD。Copy Before You Do。翻译成人话：先抄，再造。

## Current Scope

`0.6.4` adds CBD Friends: a small set of highly compatible external capabilities
that CBD may recommend or orchestrate without absorbing them into the method.

- prefer MCP when the missing piece is a bounded capability
- reuse an equivalent capability already present in the host
- recommend one original project only when the gap materially blocks current or
  repeated work
- install or authorize durable access only with the user's permission
- return control to CBD when the capability gap is filled
- do not vendor, rename, imply ownership, or create a recursive Friend router
- keep first-use adaptation, external Copy traceability, and complex-task evidence
  requirements intact

The reviewed initial set lives in `CBD-FRIENDS.md`. The catalog travels with the
portable package, but it contains no third-party code and makes no Friend a mandatory
dependency.

## Core

Before asking whether someone has already done it, first ask:

> **What the fuck are you actually trying to do?**

CBD is not a search ritual and does not force the same artifact weight onto every
task. It is a local, empirical learning loop:

```text
intent lock
→ local reality
→ existing experience
→ locally adapted decision
→ execution
→ verification
→ explicit distillation
→ profile writeback
→ target-drift check
→ better next reuse
```

CBD does not guarantee correctness. It prevents a powerful search or execution
system from confidently optimizing the wrong problem, and it turns verified
results into cleaner local knowledge instead of a pile of old files.

A complete CBD run guarantees only that Copy actually occurred and can be audited:
external references were searched, opened, and disclosed with real links. It does
not guarantee that those references were correct, sufficient, or adapted well.

## Base Is a Seed, Not a Uniform

The bundled version is a minimum coherent loop, not the one correct CBD.

Users and hosts may freely:

- rename, merge, split, or remove bundled artifacts for light work
- replace Markdown with databases, memory services, vector stores, or native files
- reuse an existing `user.md`, project truth file, decision log, or archive
- integrate Office Hour, Evals, Codegraph, Superpowers, or other workflows
- change prompts, guards, source routes, and distillation rules
- make CBD disappear into an existing operating system

For complex work, the three evidence roles must still remain fully recoverable even
when filenames or storage systems change:

1. reference map
2. method breakdown and reuse decision
3. execution contract

The invariant is not the filenames. The invariant is:

```text
know what is actually being done
→ recover local reality
→ find traceable existing references
→ adapt them to local reality
→ execute and verify
→ distill what changed
→ make the next run inherit the result
```

The best CBD is the one adapted to its actual user, host, project, and workflow.

## Auto Trigger

Run CBD when any of these are true:

- the user explicitly asks for CBD, research, comparison, or existing solutions
- the task is complex, high-risk, expensive, irreversible, or cross-module
- architecture, implementation route, product direction, or tool selection is involved
- the domain or codebase is unfamiliar
- a mature existing solution probably exists
- a similar task failed before
- a previously successful method fails under current conditions

Do not force a full run for a tiny, reversible, fully specified task. A quick
internal check may be enough, but the actual intent must still be understood.

## Mandatory First-Use Adaptation

A Skill cannot rely on a new user already knowing its concrete use cases. CBD is
especially easy to forget when it remains passive. A new installation is therefore
only **installed**, not **locally adapted**, until one real first-use loop has completed.

The agent must actively guide that first use. Do not begin with a preference
questionnaire or a large menu. Inspect available context, select one low-risk starting
point, explain the intent briefly, and move forward until a value judgment, permission
boundary, or missing decision-changing fact genuinely requires the user.

Use this fallback order:

1. **Current real task**
   - apply CBD to work the user is already trying to complete
2. **Existing tools and capabilities**
   - inspect available MCPs, Skills, connectors, files, memory, and workflows
   - compose one useful, reversible or read-only workflow and run it
3. **Search plus knowledge comparison**
   - choose a topic the user actually cares about
   - search first, compare with existing notes or memory, distill the delta, and
     propose or perform an authorized writeback
4. **CBD the Agent setup**
   - when the user has no task, tools, knowledge system, or clear idea, use this
     repository's design intent, examples, evals, and templates as starting seeds
   - search externally for suitable Skills, MCPs, memory systems, project structures,
     and workflows
   - assemble the smallest useful environment: a user understanding, a memory home,
     a project home, one real workflow, and explicit permission boundaries

The fallback is not a recursive obligation to build an entire Agent operating system.
Choose the smallest route that can produce a result the user can actually judge.

Prefer read-only and reversible actions during first use. Installing tools, sending
messages, changing external systems, or creating durable automation requires the
normal authorization boundary.

### First-Use Adaptation Record

After the user has seen a real result and had a chance to correct it, preserve a
short record in a native persistent location. Create a separate file only when no
better home exists.

```yaml
first_use_object:
inferred_real_intent:
observed_user_corrections:
active_triggers:
interaction_and_artifact_preference:
permission_boundaries:
next_run_must_change:
unresolved:
```

A few lines are enough. The record is not a biography and not a claim that the
user's intent is permanently solved. It is the first falsifiable local hypothesis.

First-use adaptation is complete only when:

```text
real use happened
→ the user saw an observable result
→ user correction or acceptance was available
→ a lightweight adaptation record was written
→ the next run knows where to read it
```

If the user postpones first use, respect that decision and record adaptation as
deferred. Do not pretend local adaptation is complete, and do not nag on every turn;
surface the invitation again when a suitable real task appears.

## CBD Friends

CBD Friends are external capabilities that complement CBD without becoming CBD.
MCP is preferred when the missing piece is search, memory, current documentation,
repository access, browser interaction, or another bounded tool capability. A Skill
may still qualify when its interaction method is the capability itself.

Use this simple route:

```text
inspect the host's existing capabilities
→ identify one material capability gap
→ use an equivalent already available, if present
→ otherwise recommend one fitting original project
→ obtain authorization for installation or durable access
→ use it only as far as needed
→ return control to CBD
```

Do not turn this into a large routing engine. Do not recursively search for a better
Friend after a suitable one is found. Do not recommend a stack because it looks
powerful. One clear gap, one fitting capability, then continue the real task.

The initial reviewed categories are:

- **Search MCP first**: reuse host-native search; otherwise consider one of the
  reviewed search MCPs in `CBD-FRIENDS.md`
- **Persistent memory**: for distilled knowledge and first-use adaptation that must
  survive sessions
- **Current technical documentation**: for version-sensitive APIs and libraries
- **GitHub capability**: for repository, issue, pull request, Actions, and project work
- **Browser verification**: when static search and documents cannot verify real page
  behavior
- **Deep intent grilling**: a rare Skill-shaped exception for explicit or repeated
  large-task ambiguity

Recommend a Friend when the user explicitly requests it, when an important current
task is materially blocked without it, or when repeated real tasks reveal the same
capability gap. Do not recommend one merely because it exists.

When recommending a Friend, disclose:

```yaml
original_project:
source:
capability_gap:
why_now:
existing_host_equivalent_checked:
permissions_or_cost:
handoff_back_to_cbd:
```

The external project's current source, license, installation instructions, and
permissions must be checked before use. Never silently install, vendor, rename, imply
ownership, or make a Friend a mandatory CBD dependency.

## Phase -1: Mandatory Intent Gate

For every meaningful CBD run, determine what the user is actually trying to do
before searching for solutions.

The default human-facing gate may be blunt:

> **What the fuck are you actually trying to do?**

Offer exactly three routes:

1. **I don't fucking know. You tell me.**
   - infer the likely goal from the current request, conversation, profiles,
     project truth, and previous results
   - present a compact Task Lock for correction
2. **Go read your fucking local profile.**
   - recover the goal and constraints from global and project-local profiles
     plus current project truth
   - do not ask the user to repeat available information
3. **Okay, listen to me carefully.**
   - accept a fresh statement of goal, constraints, and success
   - treat it as a possible profile update, not automatic permanent truth

The wording is customizable. The gate is not.

Before external search or meaningful execution, preserve a compact **Task Lock**:

```yaml
actual_goal:
local_conditions:
success_means:
not_optimizing_for:
assumptions_to_verify:
```

If it cannot be recovered reliably, ask only for missing decision-changing information.

At the Task Lock, the user and agent determine whether the run is light or complex.
Do not hard-code one universal complexity threshold. Use local signals such as risk,
reversibility, scope, unfamiliarity, cost, cross-module impact, duration,
collaboration, and audit needs. The user may explicitly override the classification.

## Phase 0: CBD the Host and Local Reality

Inspect the host's native system before imposing templates:

- persistent instructions such as `AGENTS.md`, `CLAUDE.md`, or equivalents
- installed Skills and tools
- startup, planning, execution, review, verification, and archive workflows
- project memory, checkpoints, decisions, incidents, and historical artifacts
- tool permissions and current task risk
- actual behavior from completed tasks
- global and project-local profiles, when available
- current user, environment, project, and success constraints

Answer:

1. Which CBD-like behaviors already exist?
2. Which parts are already covered by the host workflow?
3. Where does the loop actually break?
4. Which guards are still needed?
5. Where should raw evidence be archived?
6. Where should distilled global and project knowledge be maintained?
7. Does recovered local reality agree with the Task Lock?
8. Which capability gaps are real, and which are already covered by native tools?

Do not create a parallel `.cbd/` system by default. Reuse native locations.

## Two Logical Local Profiles

These are logical layers. They may use different filenames or storage systems.

### Global `LOCAL_PROFILE.md`

Stores compact cross-project knowledge that materially changes decisions:

- stable user preferences, priorities, and resource boundaries
- observed host strengths, failure patterns, and required guards
- reusable method knowledge and applicability conditions
- CBD-level lessons that generalize beyond one project

It is not a biography, transcript, or append-only diary.

### Project `LOCAL_PROFILE.md`

Stores the project's current distilled reality:

- actual goal and current success definition
- active decisions and selected solution
- rejected or deferred routes and why
- relevant constraints, assumptions, and applicability conditions
- unresolved anomalies that should reopen CBD
- pointers to detailed evidence in native project files

It does not replace README, tasks, tests, issues, or decision logs. It is the
short current-state layer distilled from them.

Preferred startup order:

```text
global LOCAL_PROFILE, including first-use adaptation when relevant
→ project LOCAL_PROFILE
→ current project truth and task files
→ current request and recent results
→ raw CBD artifacts only when traceability is needed
```

Use bundled templates only when equivalent native files do not exist.

## Adaptive Guards

Keep only the guards the host's observed behavior still needs.

| Guard | Keep enabled when the host tends to... |
|---|---|
| Intent guard | search or execute before understanding the actual goal |
| Profile guard | ignore available user, host, or project context |
| Trigger guard | forget CBD unless the user names it |
| First-use guard | finish installation without actively guiding one real adaptation loop |
| Coverage guard | skip independent references, treat local context as Copy, or stop at one convenient source |
| Friend guard | rebuild a missing capability, ignore a native equivalent, or recommend a stack without a material gap |
| Decision guard | collect references without changing or explaining the choice |
| Execution gate | start before constraints and acceptance are clear |
| Verification guard | treat plausibility as a successful result |
| Distillation guard | archive artifacts without refining reusable knowledge |
| Writeback guard | finish without updating locations later runs read |
| Drift guard | continue after the target materially changed |
| Stop guard | recurse forever after the action is stable |

A missed behavior restores that guard, not the whole ceremony.

## Runtime Loop

### 1. Lock intent

Run the Mandatory Intent Gate and preserve the Task Lock.

### 2. Recover local reality

Read global and project profiles when available, then current project truth.

### 3. Ground locally, then perform the Copy step

Inspect local reality first:

1. current project implementation and tests
2. project decisions, memory, incidents, checkpoints, and previous runs
3. distilled global and project profile knowledge

Local-first does not mean local-only. Internal artifacts and user feedback describe
local reality, constraints, and outcomes. They do not by themselves satisfy the
Copy step and must not be presented as independent external research.

For a complete CBD run, search for existing external references when the decision
concerns external facts, available solutions, standards, practices, products,
tools, methods, or claims about what others have done. Prefer:

1. maintained mature implementations and primary documentation
2. independent real-world cases and evaluations
3. failures, counterexamples, early versions, and adjacent fields when useful

Open the reference itself. A search-result snippet, generated citation, remembered
URL, or unvisited link does not count as an accessed reference.

When the host lacks reliable external search and the task requires it, treat that as
a material capability gap. Reuse an existing search connector or MCP when available;
otherwise recommend one reviewed search MCP rather than substituting internal memory
for Copy.

A purely local or explicitly offline pass may still be useful when external evidence
cannot materially change the decision. State that scope explicitly and do not call
it a complete CBD run.

Profiles are evidence, not eternal truth. Check applicability against the Task Lock.

#### Mandatory Copy disclosure: `What did you search?`

Before declaring a CBD run complete, disclose a compact record of the external
references actually searched and opened during that run. For each reference include:

```yaml
title:
url:                 # real, directly openable link
access_verified: yes # opened during this run
used_for:            # what judgment it affected
reuse:               # Adopt / Extend / Compose / Rekreate / Reject / Context only
```

The link must resolve to the referenced material and must have been opened during
the current run. Do not invent links, copy unvisited links from the user, or treat
search snippets as if the underlying source was read.

If no valid external reference is found, disclose:

- the queries, indexes, repositories, or routes attempted
- why the results were inaccessible or unusable
- `Copy incomplete: local-only decision, not a complete CBD run`

CBD guarantees that the search and references exist and are traceable. It does not
guarantee that the references or the resulting decision are correct.

### 4. Decide how to reuse

Use the lightest locally valid route:

| Signal | Action |
|---|---|
| Exact fit, maintained, compatible | **Adopt** |
| Solid base, small local gap | **Extend** |
| Several partial matches | **Compose** |
| Useful logic, incompatible implementation | **Rekreate** |
| No usable reference | **Build** |

Default preference:

```text
Adopt → Extend → Compose → Rekreate → Build
```

A technically strong reference that conflicts with local reality is not a fit.
Record what was selected, what was rejected, and why.

A Friend recommendation is also a reuse decision. Prefer the original project or a
host-native equivalent. Do not rebuild a large capability inside CBD merely to avoid
calling an external tool.

### 5. Freeze the execution boundary

Preserve enough for the executor:

- what to do
- what not to do
- compatibility and safety constraints
- acceptance tests or observable success conditions
- assumptions still needing verification

For a light task, this may be a compact inline trace or native plan.

For a complex task, preserve the full three-piece set before meaningful execution:

1. **Reference map** containing the access-verified Copy disclosure, relevant local
   context pointers, and selected or rejected references.
2. **Method breakdown and reuse decision** explaining how the references work and
   why the task will Adopt, Extend, Compose, Rekreate, Reject, or Build.
3. **Execution contract** freezing scope, exclusions, constraints, acceptance,
   verification, and unresolved assumptions.

The exact filenames are optional. Host-native equivalents are valid only when all
three roles remain complete, distinct, and recoverable.

### 6. Execute and verify against reality

CBD feeds a grounded decision into the host's native workflow, then gets out of
the way. Verification may be tests, user acceptance, observed output, business
results, or another domain-appropriate check.

A Friend does not receive broader authority than the underlying task. Read-only use
may proceed within existing permissions. Installation, authentication, durable writes,
messages, merges, releases, submissions, purchases, account changes, or other
external mutations require the normal authorization boundary.

A CBD run does not end at verification. When a task or meaningful stage reaches a
clear boundary, continue through Phases 7-9 before declaring the run complete if
the work produced unsaved evidence, a changed decision basis, reusable experience,
or an unresolved anomaly. If nothing materially changed, explicitly close with no
meaningful delta and do not mutate a profile.

### 7. Preserve raw evidence

The full three-piece evidence set is:

- reference map, including access-verified external links and `What did you search?`
- method breakdown and reuse decision
- execution contract

Outcome, incident, verification, and rerun inputs supplement that set.

For complex tasks, preserve all three in full. For light tasks, a compact inline or
native trace may cover the same information roles without creating three files.

They are evidence, not self-updating knowledge.

### 8. Distill explicitly

Phase 8 is a normal closeout step, not a human-command-only action. Run it when a
task or meaningful stage clearly ends, before switching to another task, after a
passed stage gate or a commit that closes the current unit of work, or when an
interruption would otherwise lose reusable evidence.

Do not assume rereading old artifacts equals learning.

Compare:

```text
previous distilled knowledge
+ current Task Lock
+ current references and decision
+ execution result
+ user feedback
```

Produce a compact **Distillation Delta**:

```yaml
retain:       # still valid
promote:      # stronger after real verification
narrow:       # valid only under tighter conditions
merge:        # duplicate knowledge combined
supersede:    # replaced by newer evidence
reject:       # invalid for the claimed scope
stale:        # possibly outdated; do not default-reuse
unresolved:   # conflict remains; more evidence needed
```

Distillation is an update operation, not an append-only diary. Merge duplicates,
remove obsolete defaults, narrow false generalizations, and keep profiles short.

Promotion rules:

- project decisions update the project profile
- stable cross-project user, host, method, or CBD lessons may update the global profile
- project experience becomes global only when explicitly declared global,
  repeated across materially different projects, or clearly method-level
- insufficient evidence stays in raw artifacts

### 9. Write distilled results back

```text
cross-project cognition → global LOCAL_PROFILE or native equivalent
project decisions and active solution → project LOCAL_PROFILE or native equivalent
raw sources and process → archived artifacts / native logs
```

Default startup reads distilled conclusions, not every old file.

When the Distillation Delta contains a meaningful change, write it back before
closing the task or moving to another one. When there is no meaningful delta, leave
profiles unchanged and state that no writeback was required. The human command is
an explicit recovery or audit path, not the sole trigger for Phases 8-9.

Repeated capability gaps may be distilled into a future Friend recommendation, but
do not convert one successful use into a permanent default automatically.

### 10. Check target drift before another pass

A later pass over the same task does not repeat the full Intent Gate by default.
First ask, explicitly or internally:

> **Still the same fucking thing, or did the target move?**

Routes:

1. **Same thing. Keep going.** Reuse the Task Lock and profiles.
2. **Go reread the local profile. Something feels off.** Recover local reality.
3. **No. Listen carefully, the target changed.** Reopen the full Intent Gate.

Reopen the gate when the user says the problem is wrong, success conditions
changed, execution disproves the Task Lock, profiles materially conflict, or
repeated passes fail without progress.

## Office Hour and Other Combinations

Office Hour is an optional combination for deeper onboarding, preference
elicitation, or recovering missing local reality. It is not a required organ.

CBD must remain able to:

- ask the Intent Gate
- read or create minimal local profiles
- recover local reality
- distill verified results
- update the next run's default context

Office Hour may make these richer. CBD must remain coherent without it.

CBD Friends follow the same principle. They may make a capability stronger, but CBD
must remain coherent without any specific Friend installed.

## Artifact Weight Follows Task Complexity

The user and agent decide whether the run is light or complex from the real task.
There is no universal complexity score and no requirement to classify every task
with a ceremony. Use the accepted Task Lock and local preference.

For a light task, the trace may fit in a few lines. The `What did you search?`
disclosure remains mandatory for a complete CBD run, but it may be delivered inline
or stored in a native log.

For a complex task, the complete three-piece evidence set must exist before
execution and remain recoverable afterward. It may use the bundled templates or
clear host-native equivalents, but none of the three information roles may vanish.

The storage shape is adaptable. The evidence obligation is not.

## Stop Exit

Stop and execute when one or more are true:

- the user says `开干`
- new references no longer change the action
- two consecutive passes do not change the core decision
- remaining risks are low, reversible, or explicitly accepted
- more search costs more than expected decision improvement

For recursion-prone hosts, default to no more than three CBD passes unless the
user asks for deeper research.

Friend discovery is not another CBD recursion loop. Stop looking once one suitable
existing or recommended capability fills the material gap.

## Install or Adapt CBD 0.6.4

When explicitly installing or adapting CBD:

1. inspect the host and local reality
2. identify or create logical global and project profile locations
3. merge host-adaptation fields into native files when possible
4. identify raw-evidence, verification, and writeback locations
5. enable only unsupported guards
6. add a minimal persistent trigger when authorized
7. actively guide one real first-use adaptation through the fallback order
8. preserve the lightweight First-Use Adaptation Record
9. inspect existing MCPs, Skills, and connectors before recommending a Friend
10. verify that the next run reads the adaptation and behaves differently where required

Do not install CBD Friends as part of CBD installation. Recommend an original Friend
only when the user requests it or a real capability gap justifies it, then obtain
separate authorization.

File installation succeeds when the host discovers CBD. Local adaptation succeeds
only after the user has experienced one real result and the next run inherits the
adaptation record.

## Human Commands

- **先带我跑一次 CBD**: actively select and run the lightest real first-use adaptation
- **轻 CBD 一下**: recover intent and existing experience without forcing full artifacts
- **再 CBD 一下**: find the weak layer, missing route, counterexample, failed assumption, or adaptation error
- **CBD 一下这个决定**: audit the Task Lock, local fit, decision, and evidence
- **给 CBD 找个朋友**: inspect existing capabilities, identify one material gap, and recommend one original project when justified
- **开干**: freeze scope and enter execution
- **把这次写回 CBD**: explicitly force or recover evidence preservation, distillation, and relevant profile writeback; it is not the only trigger
- **CBD 一下你自己**: inspect host behavior and adjust guards from evidence
- **去读本地档案**: reread global and project profiles
- **目标变了**: reopen the full Intent Gate

## Boundaries

CBD does not guarantee source credibility, factual correctness, optimal decisions,
perfect local understanding, or first-run executability. First-use adaptation does
not grant the agent permission to invent the user's goals or perform irreversible
setup without authorization.

CBD Friends are external projects. Their availability, behavior, pricing, licenses,
security, permissions, and maintenance may change. CBD must inspect the original
project before current use, preserve attribution, and never imply ownership or
silently install it.

For a complete run, CBD guarantees that external references were actually searched,
opened, and disclosed through real links, or that failure to find one was explicitly
reported without pretending the Copy step was complete.

It guarantees presence and traceability, not truth.

Its disciplined empirical question is:

> **What are we actually doing, what real references did we open, what fit locally,
> which capability gap was real, what happened, what was distilled, and what should
> the next run inherit?**
