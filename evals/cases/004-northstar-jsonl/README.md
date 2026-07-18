# Northstar Dispatch · Eval 004

This package contains a frozen software project and an isolated evaluation protocol.

- `project_seed/` is the pristine project snapshot.
- `orchestrator/` contains experiment instructions.
- `judge_only/` is unavailable to execution agents.
- `results/` will be created by the orchestrator.

Execution agents must receive independent copies of `project_seed/`.

The orchestrator may use `orchestrator/project_seed_manifest.json` to verify workspace copies. Execution agents must not receive that manifest.
