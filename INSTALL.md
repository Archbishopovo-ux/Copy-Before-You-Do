# Install

## Current Version

CBD **0.6.2.2** is a process compatibility patch. A complete CBD run must disclose the external references actually opened during the run with real links; local artifacts and user feedback cannot by themselves stand in for Copy.

CBD is an Agent Skill package. The portable package is:

```text
SKILL.md
host-adaptation-template.md
global-local-profile-template.md
project-local-profile-template.md
reference-map-template.md
method-breakdown-template.md
contract-template.md
```

Install the whole folder under the native Skills directory used by the target host. The installed parent folder should be named:

```text
copy-before-you-do
```

Do not treat a cloned repository elsewhere on disk as a registered Skill.

## Recommended: Agent Skills CLI

The cross-host installer supports Trae CN, Trae, Claude Code, Codex, Cursor, and other Agent Skills clients.

```bash
# Inspect the skills found in the repository
npx skills add Archbishopovo-ux/Copy-Before-You-Do --list

# Trae CN, global
npx skills add Archbishopovo-ux/Copy-Before-You-Do \
  --agent trae-cn --global --copy --yes

# Trae international, global
npx skills add Archbishopovo-ux/Copy-Before-You-Do \
  --agent trae --global --copy --yes

# Claude Code, global
npx skills add Archbishopovo-ux/Copy-Before-You-Do \
  --agent claude-code --global --copy --yes

# Codex, global
npx skills add Archbishopovo-ux/Copy-Before-You-Do \
  --agent codex --global --copy --yes

# Cursor, global
npx skills add Archbishopovo-ux/Copy-Before-You-Do \
  --agent cursor --global --copy --yes
```

For a project-only installation, omit `--global` and run the command from the project root.

For a private repository, Git must already be authenticated to GitHub.

## Native Skill Directories

| Host | Project | Global |
|---|---|---|
| Trae CN | `.trae/skills/copy-before-you-do/` | `~/.trae-cn/skills/copy-before-you-do/` |
| Trae | `.trae/skills/copy-before-you-do/` | `~/.trae/skills/copy-before-you-do/` |
| Claude Code | `.claude/skills/copy-before-you-do/` | `~/.claude/skills/copy-before-you-do/` |
| Codex | `.agents/skills/copy-before-you-do/` | `~/.agents/skills/copy-before-you-do/` |
| Cursor | `.cursor/skills/copy-before-you-do/` | `~/.cursor/skills/copy-before-you-do/` |

Two old routes must not be used as Skill registries:

- `.codex/instructions/` is not the current Codex Agent Skills directory.
- `.cursor/rules/` is for Cursor rules, not Agent Skills.

## Trae CN

Trae CN user Skills must be installed in a user or project Skills directory.

Do **not** place third-party user Skills under:

```text
~/.trae-cn/builtin_skills/
```

A repository under `builtin_skills` may exist on disk without appearing in Trae's Skills list.

### Windows PowerShell installer

From the repository root:

```powershell
# Global Trae CN installation
powershell -ExecutionPolicy Bypass -File .\install-trae-cn.ps1 -Scope global

# Project-only installation in the current directory
powershell -ExecutionPolicy Bypass -File .\install-trae-cn.ps1 -Scope project
```

The expected global file is:

```text
C:\Users\<user>\.trae-cn\skills\copy-before-you-do\SKILL.md
```

The script copies the complete seven-file package and never writes to `builtin_skills`.

### UI import

Trae can also import a community `SKILL.md` or ZIP package from:

```text
Settings → Rules & Skills → Skills → Create
```

Restart Trae CN or refresh the Skills page if a newly installed Skill does not appear immediately.

## Claude Code

Personal installation:

```bash
mkdir -p ~/.claude/skills/copy-before-you-do/
cp SKILL.md host-adaptation-template.md \
   global-local-profile-template.md project-local-profile-template.md \
   reference-map-template.md method-breakdown-template.md \
   contract-template.md \
   ~/.claude/skills/copy-before-you-do/
```

Project installation:

```bash
mkdir -p .claude/skills/copy-before-you-do/
cp SKILL.md host-adaptation-template.md \
   global-local-profile-template.md project-local-profile-template.md \
   reference-map-template.md method-breakdown-template.md \
   contract-template.md \
   .claude/skills/copy-before-you-do/
```

Claude Code discovers both locations natively. No separate `CLAUDE.md` import is required for Skill discovery, although a project may still use `CLAUDE.md` for persistent project instructions.

## Codex

Codex currently discovers repository Skills from `.agents/skills` while walking from the current directory to the repository root, and personal Skills from `~/.agents/skills`.

Personal installation:

```bash
mkdir -p ~/.agents/skills/copy-before-you-do/
cp SKILL.md host-adaptation-template.md \
   global-local-profile-template.md project-local-profile-template.md \
   reference-map-template.md method-breakdown-template.md \
   contract-template.md \
   ~/.agents/skills/copy-before-you-do/
```

Project installation:

```bash
mkdir -p .agents/skills/copy-before-you-do/
cp SKILL.md host-adaptation-template.md \
   global-local-profile-template.md project-local-profile-template.md \
   reference-map-template.md method-breakdown-template.md \
   contract-template.md \
   .agents/skills/copy-before-you-do/
```

Codex detects changes automatically. Restart it only if a newly created top-level directory does not appear.

## Cursor

Cursor Agent Skills use `.cursor/skills`, not `.cursor/rules`.

Personal installation:

```bash
mkdir -p ~/.cursor/skills/copy-before-you-do/
cp SKILL.md host-adaptation-template.md \
   global-local-profile-template.md project-local-profile-template.md \
   reference-map-template.md method-breakdown-template.md \
   contract-template.md \
   ~/.cursor/skills/copy-before-you-do/
```

Project installation:

```bash
mkdir -p .cursor/skills/copy-before-you-do/
cp SKILL.md host-adaptation-template.md \
   global-local-profile-template.md project-local-profile-template.md \
   reference-map-template.md method-breakdown-template.md \
   contract-template.md \
   .cursor/skills/copy-before-you-do/
```

The Skill can be selected from Cursor's slash-command menu when discovered.

## Other Agents

Use the host's native Agent Skills directory or install with `npx skills add` and the appropriate `--agent` identifier.

Do not copy a Claude-specific directory from `SKILL.md` metadata into every host. Installation paths belong to the installer and host, not to the CBD method itself.

## Profiles

CBD uses two logical profile layers:

```text
global LOCAL_PROFILE
→ cross-project user, host, method, and CBD cognition

project LOCAL_PROFILE
→ current project goal, decisions, active solution, and conditions
```

These are logical roles, not mandatory filenames. Prefer the host's native persistent context and project-truth files when they already work.

Recommended behavior:

1. Reuse native profile files.
2. Copy the bundled templates only when an equivalent does not exist.
3. Keep profiles short and distilled.
4. Keep raw reference maps, method breakdowns, contracts, and execution logs in the existing archive.

## Minimal Persistent Rule

Where the host supports persistent instructions, add a compact rule such as:

```markdown
## Copy Before You Do 0.6.2.2

For complex, risky, unfamiliar, architectural, or cross-module work, run CBD before significant execution.

Before searching, lock what the user is actually trying to do. Read the native global profile, project profile, and current project truth. A complete CBD run must actually search and open external references, then disclose `What did you search?` with real links. If no valid external reference is found, say so; do not treat local artifacts or user feedback alone as Copy.

After execution, verify the result, preserve raw evidence, apply a Distillation Delta, and update the relevant global and/or project profile. Before another pass, check whether the target is still the same.
```

## Trigger Conditions

CBD should trigger for:

- explicit CBD, research, comparison, or existing-solution requests
- architecture, implementation-route, product-direction, or tool-selection work
- complex, risky, expensive, irreversible, or cross-module tasks
- unfamiliar domains or codebases
- tasks where a similar method failed before

Keywords include:

- English: `research first`, `copy before`, `existing solutions`, `ground before build`
- Chinese: `先搜再动手`, `有人做过吗`, `先调研`, `抄方案`, `再 CBD 一下`, `轻 CBD`

## Verify the Installation

Confirm the actual `SKILL.md` exists in the host's native directory, then run one real task and verify the full loop:

```text
host discovers the Skill
→ model reads the Skill
→ CBD triggers
→ external reference links are verifiable, or incomplete Copy is reported explicitly
→ execution and verification
→ next-run recovery
```

Installation is not successful merely because the model says it understands CBD. It is successful when the Skill is discoverable, can trigger, and the next run inherits the distilled result.

## Adapt It

The base version may be freely changed:

- rename or merge files
- remove artifacts already covered by the host
- replace Markdown with native memory or databases
- integrate Office Hour, Evals, Codegraph, Superpowers, or other tools
- change prompts, guards, source routes, and distillation rules

The best CBD is the version fitted to the actual user, host, project, and workflow.