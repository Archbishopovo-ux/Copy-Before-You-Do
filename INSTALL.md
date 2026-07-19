# Install

## Current Version

CBD **0.6.2** is the current public seed for host adaptation and early use.

## Prerequisites

- An AI agent that supports custom Skills or persistent instructions
- Git, when installing from the repository

## Before Copying Files

CBD is a base loop, not a directory religion.

First identify where the host already keeps:

- global user / host / method cognition
- project decisions and current truth
- raw references and execution evidence
- verification results
- distilled writeback for the next run

Reuse a working `user.md`, project memory, decision log, database, or archive.
The bundled templates are fallbacks.

## Base Package

```text
SKILL.md
host-adaptation-template.md
global-local-profile-template.md
project-local-profile-template.md
reference-map-template.md
method-breakdown-template.md
contract-template.md
```

## Trae CN

Trae CN user Skills must be installed in a user or project Skills directory.
Do **not** place third-party user Skills under `~/.trae-cn/builtin_skills/`;
that is not the user Skill registry.

### Recommended: install with the Agent Skills CLI

From a shell with access to this repository:

```bash
npx skills add Archbishopovo-ux/Copy-Before-You-Do \
  --agent trae-cn --global --copy --yes
```

The expected global destination is:

```text
~/.trae-cn/skills/copy-before-you-do/SKILL.md
```

For a project-only installation, omit `--global`. The expected destination is:

```text
<project>/.trae/skills/copy-before-you-do/SKILL.md
```

For a private repository, make sure Git can already authenticate to GitHub before
running the CLI.

### Windows PowerShell installer

From the repository root:

```powershell
# Global Trae CN Skill
powershell -ExecutionPolicy Bypass -File .\install-trae-cn.ps1 -Scope global

# Project-only Skill
powershell -ExecutionPolicy Bypass -File .\install-trae-cn.ps1 -Scope project
```

The script copies the complete base package. It never writes to
`.trae-cn/builtin_skills`.

### Trae UI import

Trae can also import a community `SKILL.md` or ZIP package from:

```text
Settings → Rules & Skills → Skills → Create
```

After installing, restart Trae CN if the Skill does not appear immediately. Verify
that the Skill is visible in the Skills or `/` menu and run one real CBD task.

## Trae (international)

Trae uses the same project directory and a different global directory:

```text
Project: <project>/.trae/skills/copy-before-you-do/SKILL.md
Global:  ~/.trae/skills/copy-before-you-do/SKILL.md
```

Using the Agent Skills CLI:

```bash
npx skills add Archbishopovo-ux/Copy-Before-You-Do \
  --agent trae --global --copy --yes
```

## Claude Code

```bash
git clone https://github.com/Archbishopovo-ux/Copy-Before-You-Do.git \
  .claude/skills/copy-before-you-do/
```

Or copy manually:

```bash
mkdir -p .claude/skills/copy-before-you-do/
cp SKILL.md host-adaptation-template.md \
   global-local-profile-template.md project-local-profile-template.md \
   reference-map-template.md method-breakdown-template.md \
   contract-template.md \
   .claude/skills/copy-before-you-do/
```

Reference `SKILL.md` from the project's `CLAUDE.md` or equivalent instructions.

## Codex

```bash
mkdir -p .codex/instructions/copy-before-you-do/
cp SKILL.md host-adaptation-template.md \
   global-local-profile-template.md project-local-profile-template.md \
   reference-map-template.md method-breakdown-template.md \
   contract-template.md \
   .codex/instructions/copy-before-you-do/
```

Reference it from `AGENTS.md`, `CODEX.md`, or the host's native startup file.

## Cursor

```bash
mkdir -p .cursor/rules/copy-before-you-do/
cp SKILL.md host-adaptation-template.md \
   global-local-profile-template.md project-local-profile-template.md \
   reference-map-template.md method-breakdown-template.md \
   contract-template.md \
   .cursor/rules/copy-before-you-do/
```

## Other Agents

Place the files wherever the agent reads Skills, instructions, and persistent context.
The names and directory may be changed freely.

```bash
cp SKILL.md host-adaptation-template.md \
   global-local-profile-template.md project-local-profile-template.md \
   reference-map-template.md method-breakdown-template.md \
   contract-template.md \
   path/to/your/agent/skills/copy-before-you-do/
```

## Profiles

CBD uses two logical profiles:

```text
global LOCAL_PROFILE
→ cross-project user, host, method, and CBD cognition

project LOCAL_PROFILE
→ current project goal, decisions, active solution, and conditions
```

You do not have to create these exact files.

Preferred behavior:

1. Reuse native profile files when they already work.
2. Otherwise copy the bundled templates to startup-readable locations.
3. Keep profiles short and distilled.
4. Keep raw three-piece artifacts and execution logs in the existing archive.

Example only:

```bash
cp global-local-profile-template.md ~/.config/my-agent/LOCAL_PROFILE.md
cp project-local-profile-template.md ./LOCAL_PROFILE.md
```

Adapt the paths. Do not blindly create parallel memory systems.

## Minimal Persistent Rule

Add this to the host's native persistent instruction file and adapt the paths:

```markdown
## Copy Before You Do 0.6.2

For complex, risky, unfamiliar, architectural, or cross-module work, run CBD
before significant execution.

Before searching, lock what the user is actually trying to do. Read the native
global profile, project profile, and current project truth. Reuse internal
implementation, decisions, failures, and verified experience before searching
externally.

After execution, verify the result, preserve raw evidence, apply a Distillation
Delta, and update the relevant global and/or project profile. Before another
pass, check whether the target is still the same.
```

## Trigger Conditions

The Skill should trigger for cases such as:

- explicit CBD, research, comparison, or existing-solution requests
- architecture, implementation-route, product-direction, or tool-selection work
- complex, risky, expensive, irreversible, or cross-module tasks
- unfamiliar domains or codebases
- tasks where a similar method failed before

Keywords include:

- English: `research first`, `copy before`, `existing solutions`, `ground before build`
- Chinese: `先搜再动手`, `有人做过吗`, `先调研`, `抄方案`, `再 CBD 一下`, `轻 CBD`

## Verify the Installation

Run one real task and verify the whole loop:

```text
intent gate
→ profile read
→ grounded decision
→ execution
→ reality verification
→ explicit distillation
→ profile writeback
→ next-run recovery
```

Installation is not successful because the model says it understands CBD.
It is successful when the next run actually inherits the distilled result.

For Trae CN, also verify the actual file location:

```text
~/.trae-cn/skills/copy-before-you-do/SKILL.md
```

If the only copy is under `.trae-cn/builtin_skills`, reinstall it using the Trae
CN section above.

## Adapt It

The base version may be freely changed:

- rename or merge files
- remove artifacts already covered by the host
- replace Markdown with native memory or databases
- integrate Office Hour, Evals, Codegraph, Superpowers, or other tools
- change prompts, Guards, source routes, and distillation rules

The best CBD is the version fitted to the actual user, host, project, and workflow.
