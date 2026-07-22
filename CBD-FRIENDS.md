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
host-native search first. When the host lacks it, choose the cheapest sufficient route
instead of jumping directly to paid deep-search or crawling products.

Use this escalation order:

```text
reliable host-native search
→ lightweight free search
→ Chinese or multi-provider search when language coverage matters
→ self-hosted search when long-term control matters
→ paid deep search, extraction, or crawling only for serious research
```

Do not install several search Friends by default. Move to a heavier route only when a
material evidence gap remains, the user explicitly asks for serious research, or the
current task is valuable enough to justify the additional cost and setup.

### AnySearch MCP Server — lightweight free entry

- Source: https://github.com/anysearch-ai/anysearch-mcp-server
- Shape: hosted Streamable HTTP MCP, with proxy routes for older transports
- Role: general web search, vertical-domain search, parallel batch search, and full-page
  URL extraction
- Good fit: a host has no reliable search and the user needs a low-friction everyday
  Copy route before considering paid research tools
- Cost / boundary: it supports anonymous access without an API key, with lower rate
  limits. A key is optional and may raise limits
- Permission boundary: the project documents an Agent-assisted email registration flow.
  Creating an account, supplying a real email, receiving credentials, or persisting a
  key always requires explicit user authorization. Never register silently

AnySearch is a practical default candidate, not a permanent guarantee. It is a hosted
service and may change limits, quality, privacy terms, or availability. Open the current
source and service terms before recommending it in a real environment.

### OneSearch MCP — Chinese and multi-provider route

- Source: https://github.com/yokingma/one-search-mcp
- Shape: local MCP aggregator with browser-backed search, scraping, mapping, and content
  preparation
- Role: one interface across local browser search and providers including SearXNG,
  DuckDuckGo, Bing, Google, Tavily, Exa, Zhipu, and Bocha
- Good fit: Chinese-language discovery, mixed Chinese and international research, or a
  user who wants one search surface instead of several separate MCPs
- Free route: local browser search supports Baidu, Sogou, Bing, and Google without an
  API key; DuckDuckGo also requires no key
- Cost / boundary: local mode requires a Chromium-based browser and can encounter
  captchas, anti-automation, slower execution, or search-page changes. Paid providers
  still require their own current keys and pricing review
- Security boundary: private-network access is disabled by default. Do not enable it
  merely to make a search succeed; untrusted pages and prompt injection can otherwise
  reach internal services

For Chinese users, OneSearch is often the most useful free candidate because it can
search Baidu and Sogou locally, then switch to international or paid providers only when
the task actually needs them.

### SearXNG MCP — long-term self-hosted route

- Source: https://github.com/ihor-sokoliuk/mcp-searxng
- Shape: MCP server connected to one or more SearXNG instances
- Role: private web search, language and time filtering, pagination, URL reading,
  suggestions, caching, and instance capability discovery
- Good fit: users who repeatedly need search, want long-term control, or prefer a
  private self-hosted search layer without per-request API billing
- Cost / boundary: the MCP does not require a commercial search API key, but it still
  needs a reachable SearXNG instance. Self-hosting introduces deployment, maintenance,
  upstream-engine, reliability, and resource costs
- Public-instance boundary: do not assume a public SearXNG instance permits sustained
  Agent traffic or will remain stable. Prefer a trusted or self-hosted instance for a
  durable workflow

OneSearch can also use SearXNG as its provider. Do not install both wrappers unless the
host or workflow has a concrete reason to keep them separate.

### Exa MCP Server — serious discovery

- Source: https://github.com/exa-labs/exa-mcp-server
- Role: web search, code search, and company research
- Good fit: high-value research that needs strong discovery across implementations,
  companies, cases, and code-related references
- Cost / boundary: hosted service and API access may be required. Use it when the user
  explicitly requests serious research or lighter routes leave a material evidence gap

### Tavily MCP Server — serious extraction and site research

- Source: https://github.com/tavily-ai/tavily-mcp
- Role: search, extract, map, and crawl
- Good fit: research that needs structured reading across several pages or an entire
  documentation or product site
- Cost / boundary: hosted service and API access may be required. Search, extraction,
  mapping, crawling, and research modes can consume different amounts of quota
- Escalation boundary: do not start with crawl or research merely because the tool has
  those buttons. Begin with the cheapest sufficient search and reading path

### Chinese paid providers through OneSearch

OneSearch can route to Zhipu and Bocha when stronger Chinese commercial search is
justified. Treat these as serious-research providers, not free defaults. Check their
current pricing, account requirements, coverage, and permission boundaries before use.

### Search selection summary

```text
everyday free search        → AnySearch
Chinese / mixed-language    → OneSearch local mode
long-term private search    → SearXNG MCP or OneSearch + SearXNG
serious global discovery    → Exa
site extraction / crawling  → Tavily
serious Chinese research    → Zhipu or Bocha through an authorized provider route
```

This is guidance, not a hard router. Existing host capability, user location, task
value, privacy requirements, setup tolerance, and actual search quality decide the fit.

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
