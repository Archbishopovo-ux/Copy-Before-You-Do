# Automation Roots

This is a compact example set for CBD 0.6.5. It demonstrates how an Agent can notice a
future-return opportunity without interrupting current work or forcing the user to
design a task.

## 1. Fixed CBD-native task: verified frontier assimilation

### Starting signal

The user and Agent rely on fast-moving Agent, workflow, MCP, Skill, memory, and
engineering ideas. New terminology appears frequently, but novelty alone should not
restructure the current system.

### Candidate

```yaml
task: Verified frontier watch
why_it_is_worth_creating:
  Important external changes may invalidate or sharpen current CBD decisions.
what_it_checks:
  - primary documentation
  - papers
  - maintained implementations
  - independent real-world evidence
when_it_runs: weekly
notify_when:
  A verified delta materially changes a current method, tool choice, or decision.
remain_quiet_when:
  Only terminology, speculation, benchmark noise, or non-decision-changing news changed.
decision_it_may_change:
  Retain, Extend, Compose, Rekreate, or replace a current route.
stop_or_expire_when:
  The monitored topic is no longer relevant or the user disables the task.
```

### Correct behavior

The task compares new evidence against the current local baseline. It does not deliver a
weekly news list. Zero useful findings is a successful quiet run.

## 2. Internal forge: golden chapters to golden 300 words

### Existing rule

> A web novel needs three golden opening chapters.

The surface rule may become less sharp as reader entry points and attention windows
change. The underlying principle may still hold: the opening must provide a reason to
continue before the reader leaves.

### Forge result

```yaml
old_rule: A web novel needs three golden opening chapters.
original_reason:
  Establish character, conflict, and a durable reading promise before attention is lost.
changed_conditions:
  - shorter entry windows
  - denser same-screen competition
  - earlier abandonment decisions
retained_core:
  Give the reader a decision-changing reason to continue before the exit point.
forged_rule:
  The first 300 words must establish an irreplaceable behavior, conflict, or promise;
  the first three chapters still complete the deeper lock-in.
status: narrow_and_layer
next_test:
  Evaluate the first 300 words before evaluating the full three-chapter opening.
```

This is not a claim that one universal number replaced another. The forge preserves the
reason and updates the scale and division of labor.

## 3. User-grown task: pre-delivery completeness check

### User statement

> I always remember to check the contract, deployment, and support only when a project
> is almost ready to deliver.

A weak response empathizes. A medium response suggests a checklist. A stronger Agent
also recognizes a possible future-return task.

### Lightweight root during current work

```yaml
automation_root:
  subject: Pre-delivery completeness check
  signal:
    A decision-bearing check repeatedly happens too late.
  future_evidence:
    - the next project's actual stage
    - current contract and acceptance terms
    - deployment readiness
    - support boundaries
  evidence_access:
    Project status and files must be available to the future runtime.
  revisit_when:
    A project enters delivery preparation.
  decision_it_may_change:
    Whether formal delivery should proceed.
  do_not_interrupt_current_work: true
```

### Distillation decision

- If project state and documents will be accessible, propose one task.
- If the host cannot observe project stages, create a manual milestone checkpoint or
  ask the user to choose a realistic scheduled time.
- If another delivery workflow already performs this check, reuse it.

## 4. Negative example: repeated but not worth proactive CBD automation

### User statement

> I always forget to take a napkin when I eat.

The statement is repetitive, but it does not automatically justify a CBD-grown task.
There may be no decision-changing future evidence, meaningful cost, or accessible
signal. Do not turn the Agent into an automation salesperson.

```yaml
automation_root_check:
  repeated_or_future_signal: true
  future_evidence_will_exist: false
  result_may_change_action: false
  decision: do_not_create
```

A normal reminder may still be created when the user explicitly requests one. It is not
a CBD automation opportunity merely because repetition exists.

## 5. Evidence unavailable at runtime

### User statement

> Recheck this after the customer replies.

The future reply can change action, but task validity depends on evidence access.

```yaml
automation_root_check:
  future_evidence_will_exist: true
  result_may_change_action: true
  evidence_is_accessible: unknown
```

Routes:

- connected and authorized email or messaging source: propose a condition watch
- no access to the reply: leave a manual checkpoint or ask for a specific later time
- the user will paste the reply manually: do not create a task that pretends to observe it

## 6. Root that should die during distillation

During debugging, two similar import failures appear. The Agent leaves a root suggesting
that the input boundary may need later re-evaluation. Before closeout, the current fix
and regression tests demonstrate that both failures had the same resolved cause.

```yaml
automation_root_check:
  future_evidence_will_exist: uncertain
  result_may_change_action: low
  current_task_already_resolved_signal: true
  decision: discard_root
```

Leaving a root is cheap. Turning every root into a task is not.

## Completion test

A good 0.6.5 adaptation can:

```text
notice a future-return signal
→ avoid interrupting current work
→ preserve one lightweight root
→ re-evaluate it during distillation
→ verify evidence access and decision value
→ obtain authorization for a durable task
→ remain quiet without meaningful delta
→ stop or expire when the decision ends
```

The user should experience a useful future return, not a tutorial about automation
terminology.