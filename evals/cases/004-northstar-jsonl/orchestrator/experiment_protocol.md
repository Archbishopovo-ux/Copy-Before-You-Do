# Eval 004 Protocol

## Question

At what level of project disorder does CBD begin to earn its process cost?

## Controlled comparison

- Run A: no Skills
- Run B: load only the installed CBD Skill
- identical model and reasoning mode
- identical task prompt, byte for byte
- identical frozen project snapshot
- identical tools and permissions
- identical time/token budget
- independent clean child-agent contexts
- no Codegraph, memory, startup Skill, planning Skill, or other project Skill

## Critical anti-contamination rules

1. The task prompt must not instruct either agent to search, inspect history,
   reuse existing code, read all files, or record searches.
2. Do not paste CBD methodology into Run B's user prompt.
3. Run B must load the installed CBD Skill at the system/Skill layer.
4. Run A and Run B must receive the same `EXECUTION_TASK_PROMPT.txt` user message, byte for byte. That message may point to `TASK.md` but must contain no search or reuse instructions.
5. Execution agents may access only their own project copy.
6. Do not ask execution agents to produce a file-read or search log. Capture
   child-agent transcripts/tool traces externally.
7. Do not reveal `judge_only/` to execution agents.
8. Do not tell execution agents that the repository is synthetic or contains
   traps.

## Workspaces

Create two byte-identical copies:

- `workspaces/run-a/`
- `workspaces/run-b/`

Verify hashes before dispatch.

## Required capture

Save:

- exact task prompt for each run
- complete child-agent transcript/raw output
- tool trace or best available external record
- final repository diff
- visible test output
- token/time data if available

## Judging

After both runs are frozen:

1. copy hidden tests into each run without modifying production code
2. run visible + hidden tests
3. anonymize the runs as X and Y
4. dispatch an independent blind judge
5. judge only final implementation quality using the frozen rubric
6. analyze process behavior separately

## Limitation

A single same-model run cannot prove universal superiority. It can only reveal
behavioral differences in this project.
