# CBD as a Complementary Layer for Loop Engineering

This note treats **Loop Engineering** as a distinct approach to building continuously operating Agent systems, not as a generic programming loop.

Loop Engineering gives an Agent a repeatable operating structure:

```text
goal
→ action
→ verification
→ feedback
→ adjustment
→ next run
```

That structure can keep work moving. But a loop can still become internally closed.

```text
internal experience
→ action
→ self-evaluation
→ stronger internal belief
→ repeated action
```

When most feedback comes from the system's own history, summaries, and judgments, the loop may become more consistent without becoming better matched to the outside world. It can move conclusions from one internal layer to another while calling the movement learning.

CBD complements Loop Engineering by adding **external calibration**:

```text
internal experience
+ external references
+ real execution results
↓
comparison and selection
↓
experience refinement
↓
better next reuse
```

CBD does not replace Loop Engineering and does not create the loop. It strengthens the loop by giving it a route to evidence that did not originate inside itself.

## The purification bench

A useful Loop Engineering system should not preserve everything it experiences. It should gradually remove noise, narrow false generalizations, and retain methods that fit the current host, user, environment, and task.

CBD acts as a purification bench:

- external references challenge internal assumptions
- execution tests whether the selected method survives reality
- failures narrow the method's applicability
- repeated success strengthens confidence without turning it into permanent truth
- writeback makes the refined experience available to the next run

The result is not a universally optimal method. It is an increasingly local fit:

```text
broad borrowed method
→ locally adapted method
→ verified method
→ conditionally reusable experience
```

That fit remains valid only while the relevant needs and conditions remain stable. When requirements, environment, tools, or user intent change, CBD should reopen the comparison instead of blindly replaying the old loop.

## Why internal experience is still first

External calibration does not mean searching the outside world on every cycle.

A mature host should reuse stable internal experience when:

- the task conditions are materially unchanged
- the method has repeated verified success
- no new risk or uncertainty has appeared
- external search is unlikely to change the action

CBD should reintroduce external reference when:

- requirements or environment changed
- a previously successful method fails
- the loop begins repeating the same failure
- the host lacks evidence for a consequential decision
- mature outside experience probably exists but has not been considered

This keeps CBD from becoming permanent research theater.

## Relationship to CBD 0.6

CBD 0.6 first inspects the host's existing Loop Engineering components:

- startup and context recovery
- planning and execution workflows
- verification gates
- memory and incident records
- archive and writeback paths

It then adds only the missing calibration guards.

A host with strong startup, verification, and archive loops may need only a lightweight external-reference trigger. A host that repeatedly reinforces its own unsupported decisions may need explicit search, comparison, verification, and writeback gates.

The purpose is not to impose another loop on top of the host. It is to prevent the host's existing loops from becoming isolated feedback systems.

> **Loop Engineering keeps the system running. CBD helps what survives each loop become more appropriate to the current world.**
