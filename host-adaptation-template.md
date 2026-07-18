# CBD 0.6.2 Host Adaptation Record

> Use this only when the host has no better native place for the same information.
> The goal is not to classify the model as strong or weak. The goal is to keep
> only the guards its observed behavior needs and connect CBD to the host's real
> startup, profile, execution, verification, archive, and distillation paths.

## 1. Host Snapshot

```yaml
host_model: unknown
project:
native_rule_files: []
installed_skills: []
workflow_entries: []
global_profile_location:
project_profile_location:
current_truth_files: []
raw_evidence_locations: []
verification_tools: []
current_task_risk:
last_reviewed:
```

## 2. Intent Gate Integration

Before meaningful CBD work, the host must resolve:

> What the fuck are you actually trying to do?

| Route | Native implementation | Verified? |
|---|---|---|
| I don't know. You tell me. | infer from current context and profiles, then present a Task Lock | ✅ / ⚠️ / ❓ |
| Go read your local profile. | read global profile, project profile, and current truth | ✅ / ⚠️ / ❓ |
| Okay, listen to me carefully. | accept a fresh custom goal and constraints | ✅ / ⚠️ / ❓ |

Native Task Lock location:

```yaml
actual_goal:
local_conditions: []
success_means: []
not_optimizing_for: []
assumptions_to_verify: []
```

## 3. Existing CBD-Like Behaviors

Record evidence, not self-description.

| Behavior | Observed evidence | Status |
|---|---|---|
| Locks the actual goal before search or execution | | ✅ / ⚠️ / ❓ |
| Reads existing project truth before acting | | ✅ / ⚠️ / ❓ |
| Reads global and project-local profiles when available | | ✅ / ⚠️ / ❓ |
| Auto-triggers CBD without user naming it | | ✅ / ⚠️ / ❓ |
| Searches internal history before external references | | ✅ / ⚠️ / ❓ |
| Uses references to change or confirm a decision | | ✅ / ⚠️ / ❓ |
| Freezes constraints before significant execution | | ✅ / ⚠️ / ❓ |
| Verifies execution against reality | | ✅ / ⚠️ / ❓ |
| Distills raw results instead of merely archiving them | | ✅ / ⚠️ / ❓ |
| Writes distilled results where the next run reads them | | ✅ / ⚠️ / ❓ |
| Detects target drift before another pass | | ✅ / ⚠️ / ❓ |
| Stops when more CBD no longer changes the action | | ✅ / ⚠️ / ❓ |

## 4. Task Evidence

A model saying "I can handle the light path" does not count.

| Task | Goal locked? | Profiles read? | Reference affected decision? | Verified? | Distilled? | Written back? | Failure or gap |
|---|---:|---:|---:|---:|---:|---:|---|
| | | | | | | | |
| | | | | | | | |
| | | | | | | | |

Suggested default before relaxing a guard:

- 3 qualifying completed tasks
- no user reminder needed for the guarded behavior
- the decision was grounded in current local reality and existing experience
- execution was verified
- a Distillation Delta was applied
- the result entered a reusable location the next run actually read

## 5. Active Guards

Unknown behavior defaults to enabled.

| Guard | On / Off | Why | Evidence required to relax |
|---|---|---|---|
| Intent guard | On | | 3 correct Task Locks without user rescue |
| Profile guard | On | | 3 adequate profile recoveries |
| Trigger guard | On | | 3 qualifying auto-triggers |
| Coverage guard | On | | 3 adequate multi-route searches |
| Decision guard | On | | 3 decisions with explicit reference impact |
| Execution gate | On | | 3 tasks with constraints frozen before execution |
| Verification guard | On | | 3 reality-checked outcomes |
| Distillation guard | On | | 3 correct deltas that changed reusable knowledge |
| Writeback guard | On | | 3 outcomes later recovered from native profile files |
| Drift guard | On | | 3 later passes that correctly reused or reopened intent |
| Stop guard | On | | 3 runs that stop without user rescue |

If one behavior fails, restore that guard only. Do not reinstall every ceremony
unless the evidence says the whole loop is broken.

## 6. Native Integration Map

Prefer the host's existing files over a new CBD directory.

| CBD need | Native location | Fallback |
|---|---|---|
| Persistent trigger rule | | `AGENTS.md` / `CLAUDE.md` equivalent |
| Global distilled cognition | | `global-local-profile-template.md` |
| Project distilled decisions | | `project-local-profile-template.md` |
| Current project truth and scope | | current task or plan file |
| Reference evidence | | `reference-map.md` |
| Decision and rejected routes | | `method-breakdown.md` |
| Execution boundary | | `contract.md` |
| Verification result | | test report or task result |
| Failure / incident | | incident trace |
| Raw rerun inputs | | archive / case files |
| Distillation writeback | | global or project LOCAL_PROFILE |

## 7. Distillation Contract

The traditional CBD artifacts are raw evidence. They do not become reusable
knowledge merely because the next model can reread them.

For every meaningful verified result, generate only the changed fields:

```yaml
retain: []
promote: []
narrow: []
merge: []
supersede: []
reject: []
stale: []
unresolved: []
```

Routing:

```text
project-specific goal, decision, or solution
→ project profile

stable cross-project user, host, method, or CBD learning
→ global profile

insufficiently supported observation
→ raw archive only
```

Distillation is an update operation. Merge, replace, narrow, or mark stale;
do not turn the profiles into append-only run logs.

## 8. Minimal Persistent Rule Block

Add this only with user authorization, and adapt paths to the host:

```markdown
## Copy Before You Do 0.6.2

For complex, risky, unfamiliar, architectural, or cross-module work, run the
`copy-before-you-do` skill before significant execution, even when the user does
not explicitly name CBD.

Before searching, lock what the user is actually trying to do. Read the native
global profile, project profile, and current project truth. Reuse project
implementation, history, decisions, and failures before searching externally.

Current required guards:
- [list only guards still enabled]

After execution, verify the result, preserve raw evidence, apply a Distillation
Delta, and update [global profile location] and/or [project profile location].
A method that worked before but fails now must be marked conditional until the
conflicting conditions are understood.

Before another pass, check whether the target is still the same. Reopen the
Intent Gate only when the target, constraints, or success definition moved.
```

## 9. Reassessment

Reassess guards when:

- 3 new qualifying tasks complete
- the user had to remind the host to define the real goal
- the user had to remind the host to read local profiles
- a previously successful method fails
- context compression loses a useful behavior
- a new workflow or memory system is installed
- raw CBD files accumulate without distilled profile updates
- CBD begins generating files that later runs do not read

```yaml
keep: []
remove: []
restore: []
merge_into_host: []
next_review:
```

> The best adaptation is not the lightest one. It is the smallest one that still
> closes intent, local reality, verification, distillation, and next-run reuse.
