---
name: copy-before-you-do
description: >-
  Use CBD (Copy Before You Do) before meaningful execution to lock the user's actual
  goal, recover local reality, reuse existing internal and external experience,
  execute and verify, distill what changed, and make the next run inherit cleaner
  knowledge. Trigger for explicit CBD, research, comparison, architecture,
  implementation-route, product-direction, tool-selection, complex, risky,
  unfamiliar, expensive, irreversible, or cross-module work, and for phrases such
  as 先搜再动手, 有人做过吗, 先调研, 抄方案, 再 CBD 一下, 轻 CBD, research first,
  copy before, existing solutions, and ground before build.
license: MIT
compatibility: >-
  Compatible with Agent Skills hosts. Install into the host's native Skills
  directory; see INSTALL.md for current Claude Code, Codex, Cursor, Trae, and
  Trae CN locations.
metadata:
  version: "0.6.2.1"
  repository: "https://github.com/Archbishopovo-ux/Copy-Before-You-Do"
---

# Copy Before You Do 0.6.2.1

> CBD。Copy Before You Do。翻译成人话：先抄，再造。

## Current Scope

`0.6.2.1` is a compatibility patch. It fixes installation, discovery, and triggering across Agent Skills hosts without changing the CBD methodology.

- recover the actual intent before searching
- read the user, host, and project reality
- reuse internal and external experience
- execute and verify
- explicitly distill results into reusable local knowledge

## Core

Before asking whether someone has already done it, first ask:

> **What the fuck are you actually trying to do?**

CBD is not a search ritual and not a fixed three-file ceremony. It is a local,
empirical learning loop:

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

## Base Is a Seed, Not a Uniform

The bundled version is a minimum coherent loop, not the one correct CBD.

Users and hosts may freely:

- rename, merge, split, or remove bundled artifacts
- replace Markdown with databases, memory services, vector stores, or native files
- reuse an existing `user.md`, project truth file, decision log, or archive
- integrate Office Hour, Evals, Codegraph, Superpowers, or other workflows
- change prompts, guards, source routes, and distillation rules
- make CBD disappear into an existing operating system

The invariant is not the filenames. The invariant is:

```text
know what is actually being done
→ inspect existing experience
→ adapt it to local reality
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
global LOCAL_PROFILE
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
| Coverage guard | search one convenient source and stop |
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

### 3. Search internal and past experience first

Prefer, in order:

1. current project implementation and tests
2. project decisions, memory, incidents, checkpoints, and previous runs
3. distilled global and project profile knowledge
4. external mature implementations and primary documentation
5. failures, counterexamples, early versions, and adjacent fields when useful

Profiles are evidence, not eternal truth. Check applicability against the Task Lock.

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

### 5. Freeze the execution boundary

Preserve enough for the executor:

- what to do
- what not to do
- compatibility and safety constraints
- acceptance tests or observable success conditions
- assumptions still needing verification

Use native plan, contract, task, or decision files. Create bundled artifacts only
when the host lacks a better home.

### 6. Execute and verify against reality

CBD feeds a grounded decision into the host's native workflow, then gets out of
the way. Verification may be tests, user acceptance, observed output, business
results, or another domain-appropriate check.

A CBD run does not end at verification. When a task or meaningful stage reaches a
clear boundary, continue through Phases 7-9 before declaring the run complete if
the work produced unsaved evidence, a changed decision basis, reusable experience,
or an unresolved anomaly. If nothing materially changed, explicitly close with no
meaningful delta and do not mutate a profile.

### 7. Preserve raw evidence

The traditional three artifacts and execution logs are raw case files:

- reference evidence / reference map
- method breakdown and decision
- execution contract
- outcome, incident, or verification result
- rerun inputs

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

## Artifacts Are Optional; Information Is Not

Logical layers do not require one file per layer. Prefer the smallest storage
shape that preserves current distilled knowledge and recoverable evidence.

For a light task, the trace may fit in a few lines. For a high-risk task, it may
require full files and independent verification.

## Stop Exit

Stop and execute when one or more are true:

- the user says `开干`
- new references no longer change the action
- two consecutive passes do not change the core decision
- remaining risks are low, reversible, or explicitly accepted
- more search costs more than expected decision improvement

For recursion-prone hosts, default to no more than three CBD passes unless the
user asks for deeper research.

## Install or Adapt CBD 0.6.2.1

When explicitly installing or adapting CBD:

1. inspect the host and local reality
2. identify or create logical global and project profile locations
3. merge host-adaptation fields into native files when possible
4. identify raw-evidence, verification, and writeback locations
5. enable only unsupported guards
6. add a minimal persistent trigger when authorized
7. run one real task and verify the whole loop connects

Installation succeeds only when the next run actually inherits the distilled result.

## Human Commands

- **轻 CBD 一下**: recover intent and existing experience without forcing full artifacts
- **再 CBD 一下**: find the weak layer, missing route, counterexample, failed assumption, or adaptation error
- **CBD 一下这个决定**: audit the Task Lock, local fit, decision, and evidence
- **开干**: freeze scope and enter execution
- **把这次写回 CBD**: explicitly force or recover evidence preservation, distillation, and relevant profile writeback; it is not the only trigger
- **CBD 一下你自己**: inspect host behavior and adjust guards from evidence
- **去读本地档案**: reread global and project profiles
- **目标变了**: reopen the full Intent Gate

## Boundaries

CBD does not guarantee source credibility, factual correctness, optimal decisions,
perfect local understanding, or first-run executability.

It guarantees only a disciplined, traceable empirical question:

> **What are we actually doing, what existed, what fit locally, what happened,
> what was distilled, and what should the next run inherit?**