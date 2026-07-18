# Case: CBD Designing Itself

> A real case. CBD ran CBD on itself, and the later CBD grew out of that pass.
> Before you invent a workflow for copying before work, ask whether somebody
> already invented part of it.

---

## Phase 0 — Classify

Someone wanted an AI workflow that checked for existing work before it started
making things.

**Domain:** development / technical work  
**Complexity:** medium  
**Route:** inspect existing agent workflows, research frameworks, and adjacent tools

### The first question

> **Has anyone done this already?**

---

## Phase 1 — Reference map

The search found several related approaches. None covered the whole shape.

| Source | Type | Core move | Worth keeping |
| --- | --- | --- | --- |
| firecrawl-website-design-clone | Agent skill | Parallel search and confidence marking | A mature search method |
| search-first | Agent skill | Adopt / Extend / Compose / Build decisions | A visible reuse decision |
| before-you-build | Product review | Demand, positioning, risk, and distribution checks | A wider question set |
| reference-design-contract | Handoff pattern | A contract around references | A format that survives the handoff |

The signal was clear: each source had a useful piece, while none offered a
lightweight, cross-domain way to look before making.

---

## Phase 2 — Break it down

### Decision

**Compose.** Take the useful pieces, then make one common entrance.

| Dimension | Move | Source | Reuse confidence |
| --- | --- | --- | --- |
| Search | Parallel search and confidence marking | firecrawl | High |
| Decision | Adopt / Extend / Compose / Rekreate / Build | search-first | High |
| Risk | Demand, positioning, revenue, retention, trust, distribution | before-you-build | Medium |
| Handoff | Reference contract and anchors | reference-design-contract | High |

### What did not come along

- Domain limits did not come along. CBD had to travel from code to games and
  beyond.
- Heavy dependencies did not come along. A useful base had to fit inside a
  small skill package.

---

## Phase 3 — Contract

The first version became a general “look first, then make” workflow for agents
facing meaningful work.

Its early shape was simple: classify, map references, break down the method,
and leave a contract behind. The later templates, evals, host adaptations, and
distillation rules did not exist yet. They arrived when this first shape met
reality and started losing arguments.

### Rerun inputs

- **task:** design a CBD workflow
- **references:** firecrawl / search-first / before-you-build / reference-design-contract
- **next:** test more domains and keep whatever survives

CBD did not appear fully designed. It copied before it did, then let the
result change what “it” was.
