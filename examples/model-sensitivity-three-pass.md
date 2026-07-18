# Example · Three Passes on Model Sensitivity

```yaml
case_type: anonymized dialogue learning case
cbd_version: 0.6.2
status: exploratory; conceptual model, not a benchmark
```

## The starting question

Will an agent turn CBD into a ritual? A first answer looked only at the cost
of one task. Two later passes changed the question itself.

The case is useful for a first CBD pass because it shows that new evidence can
come from a repository, a previous result, and a user's correction. Internet
search is one possible input; it is not the definition of copying before work.

## Three passes

### Pass 1 · One-task process cost

The initial view was straightforward:

- A less capable model may need explicit steps for retrieval, comparison,
  boundaries, and writeback, while still being able to imitate those steps.
- A middle-capability model may gain a visible structural lift when those
  abilities become a reliable loop.
- A highly capable model may find a fixed checklist repetitive on one task.

This view could describe a first use. It could not explain what repeated use
changes.

### Pass 2 · Recursive use

The next correction was that CBD is learned through repeated work. A later
pass can inherit prior evidence, the agent's earlier judgment, and a user's
new observation. The result should narrow or replace the old decision, then
become the starting point for the next pass.

Repetition earns its cost only when it builds or corrects a structure. Filling
the same form again is ceremony; carrying a verified wall forward is CBD.

### Pass 3 · Capability and user multiplier

The final correction separated two variables:

```text
observed potential ~= X x 1.n

X   = the model's capability base
1.n = the user's multiplier through goal judgment,
      feedback quality, repeated use, and tradeoffs
```

This is a conceptual model, not a measured equation. It keeps model ability
and user contribution from being collapsed into one vague explanation.

## A working interpretation

| Relative behavior | What CBD may add | What can still go wrong |
| --- | --- | --- |
| More dependent behavior | Explicit structure and observable boundaries | The agent may complete the form without understanding the task |
| Partly reliable behavior | A loop that connects abilities already present but inconsistently used | Process cost can outweigh value on light tasks |
| Highly capable behavior | A way for user judgment, history, and feedback to compound over time | Capability can amplify over-execution or make a fixed ritual redundant |

These rows describe observed task behavior, not a permanent ranking of models.

## What the case leaves open

A new pass may change a decision, or it may only produce more wording. A user
may contribute the missing multiplier, or merely another preference. A guard
may close a real gap, or only look reassuring on paper.

The case does not settle those questions. It only leaves their outlines where
they can be noticed again.
