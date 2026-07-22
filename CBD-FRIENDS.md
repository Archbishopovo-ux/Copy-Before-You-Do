# CBD Friends

CBD does not need to become every tool. It needs to know when an existing capability
can fill a clear gap without taking over the method.

`CBD Friends` is a small set of external projects that are highly compatible with
CBD. They are recommendations, not bundled code, mandatory dependencies, or projects
owned by CBD.

## Default relationship

Prefer this order:

```text
use an equivalent capability already available in the host
→ use an installed Friend when it clearly fills the current gap
→ recommend one original project when the gap materially blocks the task
→ install only with user authorization
→ return control to CBD when the gap is filled
```

Do not recursively search for more Friends after a suitable capability is found. Do
not install a stack because it looks powerful. One clear gap, one fitting capability,
then continue the real task.

MCP is the preferred Friend shape because it usually adds a bounded capability while
CBD keeps control of intent, comparison, adaptation, verification, and writeback.
A Skill may still qualify when its interaction method is the capability itself.

## 1. Search MCP

Search is the closest Friend to CBD's first word: **Copy**. A complete CBD run needs
real external references that were actually searched and opened. Reuse reliable
host-native search first. When the host lacks it, recommend one search MCP rather
than pretending local context is external research.

### Exa MCP Server

- Source: https://github.com/exa-labs/exa-mcp-server
- Role: web search, code search, and company research
- Good fit: broad external discovery, finding implementations, cases, companies, and
  code-related references
- Cost / boundary: hosted service and API access may be required; search results still
  need source opening and CBD judgment

### Tavily MCP Server

- Source: https://github.com/tavily-ai/tavily-mcp
- Role: search, extract, map, and crawl
- Good fit: research that needs both discovery and structured reading across pages or
  a site
- Cost / boundary: hosted service and API access may be required; crawling is not a
  substitute for deciding which sources matter

Use one according to the existing host, account, and task. Do not recommend installing
both by default.

## 2. Basic Memory

- Source: https://github.com/basicmachines-co/basic-memory
- Shape: MCP server plus host-native integrations
- Role: persistent Markdown knowledge, semantic search, and a shared human-Agent
  knowledge graph
- Good fit: CBD's distilled knowledge and first-use adaptation need a durable home,
  especially across projects and sessions
- Cost / boundary: local mode is AGPL-3.0 and requires setup; cloud is optional and
  paid. CBD should preserve distilled deltas, not dump every raw artifact into memory

## 3. Context7

- Source: https://github.com/upstash/context7
- Shape: MCP or CLI + Skill
- Role: current, version-specific library and API documentation
- Good fit: technical CBD where outdated APIs or generic model memory would materially
  distort the implementation decision
- Cost / boundary: indexed documentation is not automatically authoritative or
  complete. Prefer the original library's primary documentation when verification
  matters

## 4. GitHub MCP Server

- Source: https://github.com/github/github-mcp-server
- Shape: official GitHub MCP server
- Role: repository context, code search, issues, pull requests, Actions, releases, and
  project workflows
- Good fit: the user's projects and execution evidence already live on GitHub
- Cost / boundary: permissions must be scoped carefully. Reading may be low risk;
  creating, updating, merging, releasing, or changing repository state requires the
  normal authorization boundary

## 5. Playwright MCP

- Source: https://github.com/microsoft/playwright-mcp
- Shape: browser automation MCP
- Role: interact with and inspect real web pages through structured browser state
- Good fit: a CBD conclusion depends on actual page behavior, forms, UI state, or a
  workflow that search snippets and static documents cannot verify
- Cost / boundary: browser interaction can mutate external state. Prefer read-only
  exploration and request permission before submissions, purchases, account changes,
  messages, or other durable actions

## Special Skill Friend: Pi Grill Me

- Source: https://github.com/majorgilles/pi-grill-me
- Shape: Pi extension / interaction Skill, not MCP
- Role: thorough Socratic planning with one focused question at a time, a shared
  checkpoint, branch coverage, and an explicit output-selection gate
- Good fit: the user explicitly requests deep grilling, or repeated large tasks show
  that lightweight CBD intent recovery is not enough
- Do not default to it for normal work. It deliberately increases interaction load and
  delays execution. Once intent is sufficiently stable, return control to CBD

## Recommendation rule

A Friend should be recommended when at least one is true:

- the user explicitly asks for that capability or project
- a current important task is materially blocked without it
- repeated real tasks reveal the same capability gap
- the user regularly performs large work where the full project adds more value than
  a lightweight CBD-native substitute

Do not recommend a Friend merely because it exists.

When recommending one, state:

```yaml
original_project:
source:
capability_gap:
why_now:
existing_host_equivalent_checked:
permissions_or_cost:
handoff_back_to_cbd:
```

CBD may learn from a Friend's public design and may orchestrate the original project,
but it must not vendor, rename, imply ownership, or silently turn the Friend into a
mandatory dependency.

## Reviewed

These projects were reviewed as external references on 2026-07-22. They may change.
Open the current source and installation documentation before recommending or using
them in a real environment.
