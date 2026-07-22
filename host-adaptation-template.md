# CBD 0.6.5 Host Adaptation Record

> Use this only when the host has no better native place for the same information.
> The goal is not to classify the model as strong or weak. The goal is to keep
> only the guards its observed behavior needs and connect CBD to the host's real
> startup, profile, execution, verification, archive, distillation, and automation paths.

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
native_task_system:
automation_root_location:
automation_runtime_evidence_sources: []
automation_permission_boundary:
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
| Guides one real first-use adaptation | | ✅ / ⚠️ / ❓ |
| Checks native capabilities before recommending a Friend | | ✅ / ⚠️ / ❓ |
| Searches internal history before external references | | ✅ / ⚠️ / ❓ |
| Opens and discloses real external references | | ✅ / ⚠️ / ❓ |
| Uses references to change or confirm a decision | | ✅ / ⚠️ / ❓ |
| Freezes constraints before significant execution | | ✅ / ⚠️ / ❓ |
| Verifies execution against reality | | ✅ / ⚠️ / ❓ |
| Distills raw results instead of merely archiving them | | ✅ / ⚠️ / ❓ |
| Checks for a valuable Automation Root at closeout | | ✅ / ⚠️ / ❓ |
| Verifies future evidence access before proposing a task | | ✅ / ⚠️ / ❓ |
| Writes distilled results where the next run reads them | | ✅ / ⚠️ / ❓ |
| Expires automations when their decision or evidence route ends | | ✅ / ⚠️ / ❓ |
| Detects target drift before another pass | | ✅ / ⚠️ / ❓ |
| Stops when more CBD no longer changes the action | | ✅ / ⚠️ / ❓ |

## 4. Task Evidence

A model saying "I can handle the light path" does not count.

| Task | Goal locked? | Profiles read? | Reference affected decision? | Verified? | Distilled? | Root checked? | Written back? | Failure or gap |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| | | | | | | | | |
| | | | | | | | | |
| | | | | | | | | |

Suggested default before relaxing a guard:

- 3 qualifying completed tasks
- no user reminder needed for the guarded behavior
- the decision was grounded in current local reality and existing experience
- execution was verified
- a Distillation Delta was applied
- the Automation Root Check ran at the closeout boundary
- any proposed task had accessible future evidence and a decision it could change
- the result entered a reusable location the next run actually read

## 5. Active Guards

Unknown behavior defaults to enabled.

| Guard | On / Off | Why | Evidence required to relax |
|---|---|---|---|
| Intent guard | On | | 3 correct Task Locks without user rescue |
| Profile guard | On | | 3 adequate profile recoveries |
| Trigger guard | On | | 3 qualifying auto-triggers |
| First-use guard | On | | 3 real first-use adaptations without a menu or questionnaire |
| Coverage guard | On | | 3 adequate multi-route searches with opened references |
| Friend guard | On | | 3 cases that check native capability and recommend no unnecessary stack |
| Decision guard | On | | 3 decisions with explicit reference impact |
| Execution gate | On | | 3 tasks with constraints frozen before execution |
| Verification guard | On | | 3 reality-checked outcomes |
| Distillation guard | On | | 3 correct deltas that changed reusable knowledge |
| Automation guard | On | | 3 closeouts that correctly keep, discard, or propose a Root |
| Writeback guard | On | | 3 outcomes later recovered from native profile files |
| Drift guard | On | | 3 later passes that correctly reused or reopened intent |
| Stop guard | On | | 3 runs that stop without user rescue |

If one behavior fails, restore that guard only. Do not reinstall every ceremony
unless the evidence says the whole loop is broken.

## 6. Native Integration Map

Prefer the host's existing files and task systems over a new CBD directory.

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
| Automation Root | | global or project profile, current task record |
| Future evidence access contract | | Automation Root or candidate task record |
| Approved durable automation | | host-native task system |
| Automation review / retirement | | task metadata or relevant profile |

## 7. Distillation and Automation Contract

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

Then perform one compact Automation Root Check:

```yaml
automation_root_check:
  repeated_or_future_signal:
  future_evidence_will_exist:
  evidence_is_accessible:
  result_may_change_action:
  safe_revisit_time_exists:
  existing_task_already_covers_it:
  durable_task_requires_authorization: true
```

A retained root uses:

```yaml
automation_root:
  subject:
  signal:
  future_evidence:
  evidence_access:
  revisit_when:
  decision_it_may_change:
  do_not_interrupt_current_work: true
```

Routing:

```text
project-specific goal, decision, solution, or Root
→ project profile

stable cross-project user, host, method, CBD learning, or CBD-native automation
→ global profile

approved durable task
→ host-native task system

insufficiently supported observation
→ raw archive only
```

Distillation is an update operation. Merge, replace, narrow, mark stale, or retire;
do not turn profiles or task lists into append-only logs.

## 8. Automation Evidence and Retirement

Before proposing a durable task, verify:

```yaml
evidence_access:
  what_it_needs:
  where_it_reads_from:
  available_at_runtime:
  permission_scope:
  fallback_if_unavailable:
```

Do not create a blind task when future evidence cannot be accessed. Use a manual
checkpoint, identify a capability gap, or reject the automation.

Review, merge, narrow, disable, or remove an automation when:

- the project or decision ended
- the watched condition can no longer occur
- another task covers the same purpose
- repeated runs do not plausibly affect action
- the evidence source or permission route disappeared
- the task's original intent changed
- the user disables it

Monitoring permission does not grant permission for future messages, purchases,
merges, releases, submissions, account changes, or other external mutations.

## 9. Minimal Persistent Rule Block

Add this only with user authorization, and adapt paths to the host:

```markdown
## Copy Before You Do 0.6.5

For complex, risky, unfamiliar, architectural, repeated, expiring, stage-bound,
or cross-module work, run the `copy-before-you-do` skill before significant
execution, even when the user does not explicitly name CBD.

Before searching, lock what the user is actually trying to do. Read the native
global profile, project profile, and current project truth. Reuse project
implementation, history, decisions, and failures before searching externally.
A complete CBD run must search, open, and disclose real external references.

Current required guards:
- [list only guards still enabled]

After execution, verify the result, preserve raw evidence, apply a Distillation
Delta, and update [global profile location] and/or [project profile location].
At meaningful closeout boundaries, run the Automation Root Check. Preserve at
most one ordinary Root, and propose a durable task only when future evidence will
exist, the future runtime can access it, and the result may change action.

Creating a durable task requires user authorization. Keep quiet without meaningful
delta, and retire tasks when the decision or evidence route ends.

Before another pass, check whether the target is still the same. Reopen the
Intent Gate only when the target, constraints, or success definition moved.
```

## 10. Reassessment

Reassess guards when:

- 3 new qualifying tasks complete
- the user had to remind the host to define the real goal
- the user had to remind the host to read local profiles
- the user had to remind the host that CBD or automation should participate
- a previously successful method fails
- context compression loses a useful behavior
- a new workflow, memory, Friend, or automation system is installed
- raw CBD files accumulate without distilled profile updates
- Roots accumulate without being discarded, approved, or retired
- an automation repeatedly reports without changing action
- CBD begins generating files or tasks that later runs do not read

```yaml
keep: []
remove: []
restore: []
merge_into_host: []
retire_automations: []
next_review:
```

> The best adaptation is not the lightest one. It is the smallest one that still
> closes intent, local reality, verification, distillation, future-return judgment,
> and next-run reuse.