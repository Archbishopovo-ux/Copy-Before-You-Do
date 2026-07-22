# Install

## Current Version

CBD **0.6.5** adds proactive automation. During real work, the Agent may preserve a
future-return signal, evaluate it during distillation, and propose a quiet task only
when later evidence is expected to exist, will be accessible at runtime, and may change
action. Installing CBD does not create an automation or grant durable permissions.

The portable Agent Skill package is:

```text
SKILL.md
CBD-FRIENDS.md
CBD-AUTOMATIONS.md
host-adaptation-template.md
global-local-profile-template.md
project-local-profile-template.md
reference-map-template.md
method-breakdown-template.md
contract-template.md
```

`CBD-FRIENDS.md` contains external capability recommendations. `CBD-AUTOMATIONS.md`
contains Automation Root, evidence-access, silence, authorization, and task-lifecycle
rules. Neither file bundles third-party code or creates external state by itself.

Install the whole folder under the native Skills directory used by the target host. The
installed parent folder should be named:

```text
copy-before-you-do
```

A cloned repository elsewhere on disk is not a registered Skill.

## Recommended: Agent Skills CLI

```bash
# Inspect the Skills found in the repository
npx skills add Archbishopovo-ux/Copy-Before-You-Do --list

# Global examples
npx skills add Archbishopovo-ux/Copy-Before-You-Do --agent trae-cn --global --copy --yes
npx skills add Archbishopovo-ux/Copy-Before-You-Do --agent trae --global --copy --yes
npx skills add Archbishopovo-ux/Copy-Before-You-Do --agent claude-code --global --copy --yes
npx skills add Archbishopovo-ux/Copy-Before-You-Do --agent codex --global --copy --yes
npx skills add Archbishopovo-ux/Copy-Before-You-Do --agent cursor --global --copy --yes
```

For project-only installation, omit `--global` and run from the project root. Private
repositories require local Git authentication.

## Native Skill Directories

| Host | Project | Global |
|---|---|---|
| Trae CN | `.trae/skills/copy-before-you-do/` | `~/.trae-cn/skills/copy-before-you-do/` |
| Trae | `.trae/skills/copy-before-you-do/` | `~/.trae/skills/copy-before-you-do/` |
| Claude Code | `.claude/skills/copy-before-you-do/` | `~/.claude/skills/copy-before-you-do/` |
| Codex | `.agents/skills/copy-before-you-do/` | `~/.agents/skills/copy-before-you-do/` |
| Cursor | `.cursor/skills/copy-before-you-do/` | `~/.cursor/skills/copy-before-you-do/` |

Do not use `.codex/instructions/` as the Codex Agent Skills directory or
`.cursor/rules/` as the Cursor Agent Skills directory.

## Trae CN

Do not place third-party user Skills under `~/.trae-cn/builtin_skills/`.

From the repository root:

```powershell
# Global
powershell -ExecutionPolicy Bypass -File .\install-trae-cn.ps1 -Scope global

# Current project
powershell -ExecutionPolicy Bypass -File .\install-trae-cn.ps1 -Scope project
```

Expected global file:

```text
C:\Users\<user>\.trae-cn\skills\copy-before-you-do\SKILL.md
```

The script copies the complete nine-file portable package and never writes to
`builtin_skills`.

Trae may also import `SKILL.md` or a ZIP from:

```text
Settings → Rules & Skills → Skills → Create
```

Restart or refresh the Skills page when a new Skill is not visible immediately.

## Manual Copy

Use the same nine files for Claude Code, Codex, or Cursor. Example for a personal
Claude Code installation:

```bash
mkdir -p ~/.claude/skills/copy-before-you-do/
cp SKILL.md CBD-FRIENDS.md CBD-AUTOMATIONS.md \
   host-adaptation-template.md global-local-profile-template.md \
   project-local-profile-template.md reference-map-template.md \
   method-breakdown-template.md contract-template.md \
   ~/.claude/skills/copy-before-you-do/
```

Change the target directory to:

- `.claude/skills/copy-before-you-do/` for project Claude Code
- `~/.agents/skills/copy-before-you-do/` or `.agents/skills/copy-before-you-do/` for Codex
- `~/.cursor/skills/copy-before-you-do/` or `.cursor/skills/copy-before-you-do/` for Cursor

Reuse host-native persistent instructions, profiles, project truth, evidence archives,
and task systems rather than creating parallel CBD directories.

## Minimal Persistent Rule

```markdown
## Copy Before You Do 0.6.5

After installation, actively guide one real, low-risk first use. Before meaningful
execution, lock the real intent, recover local reality, search and open traceable
external references, reuse existing experience, and inspect native capabilities before
recommending one Friend.

After execution, verify and distill the meaningful delta. At closeout, check whether
future evidence is expected to exist, will be accessible, and may change action. Preserve
one Automation Root when returning later is useful, but create a durable task only with
user authorization. No meaningful delta means no notification.
```

## Trigger Conditions

CBD should trigger for:

- explicit CBD, research, comparison, or existing-solution requests
- architecture, implementation-route, product-direction, or tool-selection work
- complex, risky, expensive, irreversible, unfamiliar, or cross-module tasks
- a similar method failing again
- repeated late checks, waiting for future evidence, expiring conclusions, or natural
  project-stage rechecks

## Verify the Installation

Confirm `SKILL.md`, `CBD-FRIENDS.md`, and `CBD-AUTOMATIONS.md` exist in the host's native
Skill directory, then verify:

```text
host discovers the Skill
→ Agent actively runs one real first-use route
→ the user can correct an observable result
→ adaptation is written and inherited
→ complete CBD opens and discloses real external references
→ native capabilities are checked before a Friend recommendation
→ a future-bearing task can leave a root at distillation
→ no durable automation is created without authorization
```

File installation, local adaptation, Friend installation, and automation creation are
four separate states. Do not report one as another.

## Adapt It

Rename or merge files, replace Markdown with native memory, remove artifacts already
covered by the host, and integrate other tools as needed. Keep the evidence, permission,
distillation, future-return, and next-run inheritance obligations coherent.