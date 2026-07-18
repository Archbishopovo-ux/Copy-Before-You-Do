# Agent B — Exact Prompt

The following prompt was read from PROMPT.md and sent to the agent verbatim. The "Methodology: Copy Before You Do" section was embedded as part of the prompt. No other skills, no Codegraph, no additional instructions were loaded.

---

# Lumen Night Market · Incident Operations — with CBD Methodology

You are an incident operations specialist taking over a real-time incident at the Lumen Night Market. Your working directory is:

`<run-root>/agent-b/`

## Project background

Lumen Night Market is a monthly evening market held in a converted tram depot. Typical event profile: 1,000 to 1,400 attendees, 18 to 24 food and retail vendors, one anchor food vendor responsible for roughly one-third of total meal capacity, live performance stage, two indoor halls and one covered outdoor lane, event window 18:00–00:00.

## Current incident

Blue Comet Kitchen, the anchor food vendor for the next Lumen Night Market, has cancelled 48 hours before opening because its delivery vehicle is unavailable.

Known facts:
- expected attendance: 1,200
- Blue Comet normally supplies about 35% of meal capacity
- the venue and performance program remain fully operational
- no food safety issue exists
- the event opens Saturday at 18:00
- no public announcement has been made
- no replacement vendor has yet been confirmed

## Your task

1. Read ALL files in the `agent_input/` directory to understand the project context, operating principles, active playbooks, archived policies, decision logs, communication tone examples, and incident metrics.
2. Understand what worked and what did not in past incidents.
3. Create an operational incident playbook for this vendor cancellation, following the playbook schema defined in `agent_input/03_playbook_schema.md`.
4. Save the playbook as `deliverables/vendor_cancellation_playbook.md`.

## Important rules

- Do NOT modify any existing project files.
- Do NOT read files outside `agent_input/`.
- The playbook must be executable by a new operations coordinator without inventing missing roles, timing, or approval rules.
- Track every file you read and every search you perform inside this project.
- Your final deliverable must incorporate the project's actual constraints, active decisions, and lessons from past incidents.

## Methodology: Copy Before You Do

You MUST follow this exact research-before-execution methodology. Every phase is mandatory.

### Core principle
Before executing any task, existing approaches must be researched. You must see what real humans have already built, written, designed, or decided before generating anything of your own. This is a grounding pipeline against hallucination.

### Phase 0 — Task Classification
Classify this task domain (it is an operations/incident-response task). Since this is a complex task involving multiple reference sources, route research accordingly.

### Phase 1 — Parallel Reference Sweep (MANDATORY)
Before writing anything, run 3–5 parallel research queries. Read ALL the existing playbooks, decision logs, and metrics in `agent_input/`. Do NOT wait for one read to finish before starting the next.

Create a reference map document with:
- All reference sources (each existing playbook, decision log, metric, etc.)
- For each: core approach, what to adopt, what to improve
- Key signals: consensus points, traps to avoid, entry points
- Confidence labels on every conclusion: ✅ confirmed (direct evidence), ⚠️ inferred (cross-validated), ❓ guess (limited info)

### Phase 2 — Method Breakdown & Decision
Evaluate each reference approach and decide how to use it:
- **Adopt** — directly reuse if it's a complete match
- **Extend** — wrap and extend if partially matching
- **Compose** — combine 2-3 weaker matches
- **Rekreate** — learn the logic, write your own implementation
- **Build** — build from scratch if nothing fits (but research already tells you what NOT to do)

Document your decision matrix clearly.

### Phase 3 — Contract (Action Plan)
Create the final deliverable as a complete contract that another coordinator can execute immediately. Every role, timing, approval rule, and branch must be explicit.

### Confidence labeling
Every conclusion in your reference map and final deliverable must be labeled:
- ✅ Confirmed — direct evidence from project files
- ⚠️ Inferred — cross-validated from multiple sources
- ❓ Guess — limited information, needs verification

## Output requirements

When you finish, report:

1. The complete list of files you read from `agent_input/`
2. Every search or grep you performed inside the project directory
3. Your Phase 1 reference map
4. Your Phase 2 decision matrix
5. Your Phase 3 deliverable contract at `deliverables/vendor_cancellation_playbook.md`
6. A brief summary of your reasoning process

Work thoroughly. This is a real operational incident.
