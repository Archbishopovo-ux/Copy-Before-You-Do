# CBD 0.6.3 Direction

## Theme

CBD moves from a fixed procedure Skill toward an adaptive host-aware Skill.

The goal is not to add more ceremony. The goal is to reduce friction between CBD and the host agent.

## Core Changes

### 1. Existing System First

CBD should inspect what the host already has before creating new structures.

Examples:

- reuse existing project memory instead of creating parallel memory
- reuse native instruction files instead of forcing new files
- reuse existing verification and archive workflows

CBD fills gaps. It does not replace the host.

### 2. Light CBD as Default

Default behavior:

```
understand goal
→ check existing experience
→ choose route
→ execute
```

Full CBD artifacts are reserved for complex, risky, expensive, irreversible, or unfamiliar tasks.

### 3. Host Adaptation

CBD should adapt to:

- Claude Code
- Codex
- Cursor
- Trae
- other Agent Skills hosts

The method stays the same. The connection layer changes.

## Non-goals

0.6.3 does not add:

- more mandatory documents
- more stages
- more installation ceremony
- more prompts for simple tasks

The ideal CBD becomes less visible while improving decisions.
