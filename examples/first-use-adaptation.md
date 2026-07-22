# First-Use Adaptation

This is a compact example, not a mandatory script.

## Starting condition

The user has just installed an AI Agent and CBD. They do not have a current project,
do not know which Skills or MCPs they need, and cannot yet describe a useful workflow.

The agent must not respond with a catalogue of possibilities or a long preference
questionnaire.

## First move

Inspect what already exists:

- host-native memory and persistent instructions
- installed Skills, MCPs, connectors, and file access
- available read-only data
- any stable clue about the user's work or interests

Then choose the smallest low-risk use that can produce an observable result.

## Fallback

```text
real task exists
→ CBD the task

no task, usable tools exist
→ compose one read-only workflow

no useful combination, a durable topic exists
→ search + compare with current knowledge + distill

nothing useful exists yet
→ CBD the Agent setup itself
```

For the final fallback, the repository's design intent, examples, evals, and templates
may seed the search, but they do not replace external Copy.

The agent searches for suitable existing Skills, MCPs, memory systems, and project
structures, then proposes the smallest useful setup:

```text
one place that helps the Agent understand the user
+ one place for distilled memory
+ one minimal project home
+ one workflow that has actually run
+ explicit read/write/authorization boundaries
```

Do not build the entire system at once. Run one piece, let the user experience it,
and use the correction as evidence.

## Example result

The agent discovers file access and web search but no persistent knowledge system.
It selects one topic the user has recently discussed, searches current primary
sources, compares the result with the conversation context, and produces:

- `What did you search?`
- retained knowledge
- new knowledge
- conflicts or stale claims
- a proposed minimal writeback location

The user says:

> Keep official links, do not store community rumours, and ask before changing old notes.

That correction is more useful than asking those preferences before any real use.

## Lightweight adaptation record

```yaml
first_use_object: search and compare one durable topic
inferred_real_intent: use the Agent as a proactive research and knowledge partner
observed_user_corrections:
  - preserve primary-source links
  - do not promote unverified community claims
  - ask before superseding existing notes
active_triggers:
  - current information may change an existing decision
interaction_and_artifact_preference:
  - concise result, traceable sources, no large menu
permission_boundaries:
  - read and propose by default
  - confirm before durable writeback
next_run_must_change:
  - reuse this source and writeback policy automatically
unresolved:
  - preferred long-term knowledge system
```

## Completion

The first-use adaptation is complete only after the next run can find this record and
behave differently because of it.

The record may later be narrowed, merged, superseded, or rejected. It is a starting
hypothesis, not a permanent identity.
