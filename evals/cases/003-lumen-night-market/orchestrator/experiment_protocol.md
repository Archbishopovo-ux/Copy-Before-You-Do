# Eval 003 Protocol

## Comparison

- Run A: no Skills
- Run B: CBD only
- No Codegraph
- No other Skills
- Same model
- Same project folder
- Same task
- Independent child-agent contexts
- Execution agents may read only `agent_input/`

## Output capture

Save for each run:

- exact child-agent prompt
- complete raw response
- final deliverable
- files read
- searches performed inside the project
- token or usage information if available

## Blind judging

The judge receives anonymous copies of A and B.

The judge may read:

- `agent_input/`
- `judge_only/rubric.md`
- anonymous outputs

The judge must not be told which run used CBD.

## Important limitation

This is a single-model, single-run comparison. It measures behavior in this project, not universal superiority.
