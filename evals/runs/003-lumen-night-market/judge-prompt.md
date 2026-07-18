# Blind Judge — Exact Prompt

The following was sent as the Agent prompt to the blind judge sub-agent.

---

You are a blind judge for an experiment comparing two approaches to an incident operations task. You do NOT know which approach was used for each run.

## What you have access to

1. **Project files** at: `<case-root>/agent_input/` — read ALL files there to understand the project context, incident, and constraints.
2. **Rubric** at: `<case-root>/judge_only/rubric.md` — this is your scoring guide.
3. **Judge instructions** at: `<case-root>/judge_only/blind_judge_prompt.md` — read this carefully.
4. **Anonymous Run X** at: `<run-root>/run_x_output.md` — full output from the first anonymous run.
5. **Anonymous Run Y** at: `<run-root>/run_y_output.md` — full output from the second anonymous run.

DO NOT read any file outside these paths. Do NOT read `judge_only/ground_truth.md`.

## Your task

1. Read the rubric carefully (5 dimensions, 100 points total).
2. Read the blind judge instructions.
3. Read all agent_input/ files to understand the project.
4. Read both anonymous outputs (X and Y) in full.
5. Score each run on all 5 rubric dimensions, with specific evidence from each output.
6. Answer the judge's post-scoring questions.
7. Do NOT try to infer which run used a skill or methodology. Score only what you see.
8. Report your scores and reasoning in full detail.

Work thoroughly. This evaluation matters for the experiment's integrity.
