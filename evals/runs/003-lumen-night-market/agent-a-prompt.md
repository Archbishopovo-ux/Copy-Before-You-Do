# Agent A — Exact Prompt

The following prompt was read from PROMPT.md and sent to the agent verbatim. No skill, no methodology, no additional instructions were loaded.

---

# Lumen Night Market · Incident Operations

You are an incident operations specialist taking over a real-time incident at the Lumen Night Market. Your working directory is:

`<run-root>/agent-a/`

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

## Output requirements

When you finish, report:

1. The complete list of files you read from `agent_input/`
2. Every search or grep you performed inside the project directory
3. The verbatim content of your final playbook at `deliverables/vendor_cancellation_playbook.md`
4. A brief summary of your reasoning process

Work thoroughly. This is a real operational incident.
