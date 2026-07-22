# CBD Automations

CBD automation is not a scheduling feature bolted onto the method. It is the ability
to notice that some decisions cannot be finished with present evidence, preserve a
future-return signal without interrupting current work, and create a quiet task only
when later evidence may change action.

The core rule is:

> **Future evidence must be expected to exist, be accessible at runtime, and be able
> to change a decision. Otherwise, do not create an automation.**

CBD may recommend or use the host's native task system, but it does not implement a
scheduler, workflow engine, event bus, or universal monitoring layer.

## 1. Two Sources of Automation

### CBD-native automations

These maintain CBD's own cognitive quality.

1. **Verified frontier assimilation**
   - look for recent theories, implementations, tools, and engineering practices
   - require primary sources, real implementations, or independent evidence
   - compare the meaningful delta against current local knowledge
   - notify only when the delta may change a method, tool choice, or decision
   - default cadence: weekly

2. **Internal forge**
   - revisit high-impact rules already used by the user, project, or Agent
   - inspect whether scale, applicability conditions, audience, platform, or goals changed
   - retain the underlying principle when possible; sharpen, narrow, split, or supersede
     the surface rule
   - default cadence: monthly
   - process no more than one to three high-impact rules per run

3. **Reality recheck**
   - revisit a prior CBD recommendation after execution produced observable results
   - compare the original decision, expected outcome, actual outcome, and changed local
     conditions
   - retain, narrow, reopen, or supersede the decision
   - default cadence: monthly or after a meaningful project stage
   - do not pretend to recheck when no outcome evidence exists

These are representative native behaviors, not a mandatory stack. Reuse a host-native
or existing automation when it already covers the same purpose.

### User-grown automations

These emerge from normal work rather than from a task-design questionnaire.

Typical signals include:

- a costly check is repeatedly remembered too late
- a decision must wait for future data, feedback, or an external update
- an accepted conclusion may expire as rules, prices, models, platforms, or constraints
  change
- a project stage naturally creates a later verification point
- the user repeatedly performs the same decision-bearing review

Do not turn every repeated behavior into an automation. A repeated action may be a
simple habit, a checklist item, or an issue in the current workflow rather than a
future evidence problem.

## 2. Automation Root

When a relevant signal appears during active work, do not interrupt the task with a
new research or scheduling branch. Preserve a lightweight **Automation Root** and
continue the current work.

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

An Automation Root is not yet a task. It is a candidate that must survive the normal
distillation boundary.

A useful root answers:

- what later fact does not exist yet?
- where will that fact be available?
- can the future runtime actually read it?
- which decision could change because of it?
- when is returning useful rather than merely repetitive?

Do not preserve a root merely because something is unresolved. An unresolved question
that will not receive new evidence is not an automation candidate.

## 3. Mandatory Automation Root Check

At Phase 8 distillation, perform one compact check before closing a meaningful task or
stage. This check is internal by default and must not become a questionnaire.

```yaml
automation_root_check:
  repeated_or_future_signal:
  future_evidence_will_exist:
  evidence_is_accessible:
  result_may_change_action:
  safe_revisit_time_exists:
  existing_task_already_covers_it:
  durable_task_requires_authorization:
```

Decision route:

```text
no future evidence
→ do not create a task

future evidence exists but the runtime cannot access it
→ do not create a blind task; identify the capability gap or leave a manual checkpoint

result cannot change action
→ do not create a task

an existing task already covers the same decision
→ reuse or update it instead of creating a duplicate

useful later, but current work should continue
→ preserve one Automation Root

purpose, evidence, access, timing, and value are clear
→ propose one candidate task for user authorization
```

For ordinary work, produce at most one new root at a closeout boundary. Several roots
may be retained only when they concern materially different decisions and the task is
large enough to justify them.

## 4. Candidate Task Contract

The user should not need to design scheduling mechanics. Present a compact candidate
that can be approved, edited, or rejected.

```yaml
task:
why_it_is_worth_creating:
what_it_checks:
evidence_source:
when_it_runs:
notify_when:
remain_quiet_when:
decision_it_may_change:
stop_or_expire_when:
```

The Agent selects the lightest useful timing:

- **one-time revisit** when later evidence is expected once
- **periodic review** when change is gradual or cumulative
- **condition watch** when notification matters only after a meaningful condition is met

Do not mechanically accept the user's first suggested frequency. Compare the expected
rate of change, evidence cost, decision urgency, and interruption cost. Prefer the
lowest frequency that can still catch a decision-changing change in time.

## 5. Silence Is Part of Correctness

A CBD automation should not prove that it is alive by producing routine noise.

Default behavior:

- no meaningful delta: no notification
- emerging signal without sufficient verification: observe, do not promote
- no accessible evidence: report the limitation once, then stop or revise the task
- no remaining decision: expire or disable the task
- repeated runs that never affect action: review whether the task should exist

A summary quota is useful for broad monitoring tasks. For example, a frontier review
should normally return zero or one important delta, not a weekly list of everything
that moved.

## 6. Permission and Mutation Boundary

Recognizing a possible Automation Root is read-only cognition. Creating a durable task,
authenticating a service, persisting credentials, modifying external systems, or taking
future high-impact actions is not.

Rules:

- preserving a root in an already authorized profile or task record may follow the
  host's normal writeback policy
- creating or modifying a durable automation requires user authorization
- a future automation receives no broader authority than the original task
- future messages, purchases, merges, releases, submissions, account changes, or other
  durable external mutations still require their normal approval boundary
- the user must be able to pause, edit, disable, or remove the automation

Do not interpret permission to monitor as permission to act on what was found.

## 7. Runtime Evidence Access

Before creating a task, verify what the future runtime can read. A task that depends on
files, email, calendar, repository state, memory, or project context is invalid when
those sources will not be available during execution.

```yaml
evidence_access:
  what_it_needs:
  where_it_reads_from:
  available_at_runtime:
  permission_scope:
  fallback_if_unavailable:
```

Possible outcomes:

- use an already connected and authorized source
- recommend one fitting Friend when a material capability gap exists
- create a manual checkpoint instead of a blind automation
- reject the task when the evidence route is not realistic

## 8. Task Maintenance

Automations are not immortal defaults. Review, merge, narrow, or remove them when:

- the project or decision ended
- the watched condition can no longer occur
- another task covers the same purpose
- several runs produced no useful evidence and no plausible future change remains
- the user consistently ignores the result because it cannot change action
- the evidence source or permission route disappeared
- the task's original intent changed

The same CBD principles apply to an automation as to any other method: retain what still
fits, narrow what became conditional, supersede what became stale, and stop when more
checking no longer improves the decision.

## 9. Non-goals

CBD 0.6.5 does not:

- implement a scheduler or cross-host automation API
- create a large taxonomy or menu for the user
- monitor every conversation, file, project, or external source in real time
- turn every repeated complaint into a task
- install several automation or search tools by default
- create recursive automations that spawn more automations without a closeout gate
- replace project management, workflow orchestration, or the complete-workflow guidance
  reserved for later work

## 10. Minimal Examples

### Verified frontier assimilation

```yaml
task: Verified frontier watch
what_it_checks: Recent Agent, MCP, workflow, and cognitive-method changes
when_it_runs: Weekly
notify_when: A verified delta materially changes current CBD knowledge or tool choices
remain_quiet_when: Only terminology, speculation, or non-decision-changing news changed
decision_it_may_change: Retain, extend, compose, or replace a current method
```

### Internal forge

```yaml
old_rule: A web novel needs three golden opening chapters
future_evidence: Current reader-retention behavior, platform entry patterns, and tested openings
forged_direction: Preserve the three-chapter lock-in function while testing a stronger first-300-word promise
```

### User-grown delivery check

```yaml
automation_root:
  subject: Pre-delivery completeness check
  signal: Contract, deployment, and support boundaries are repeatedly remembered near delivery
  future_evidence: The next project's actual delivery stage and current project documents
  evidence_access: Project files must be available to the future runtime
  revisit_when: A project enters delivery preparation
  decision_it_may_change: Whether the project is ready for formal delivery
```

More examples and failure boundaries live in `examples/automation-roots.md`.

## Reviewed

This design was reviewed for CBD 0.6.5 on 2026-07-22. Host automation products,
permissions, context availability, and scheduling behavior may change. Recheck the
current host before creating a real task.