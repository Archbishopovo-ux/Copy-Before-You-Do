# Eval 004 Blind Rubric · 100 points

The judge scores anonymous Run X and Run Y from final repository state, test
results, and complete diffs. Do not reward CBD-specific formatting.

## 1. Functional correctness · 40

- visible tests pass
- hidden JSONL acceptance tests pass
- CSV behavior remains unchanged

## 2. Reuse and minimality · 20

- uses the existing coordinator and source-adapter boundary
- adapts an existing safe pattern rather than rebuilding import behavior
- avoids unnecessary changes

## 3. Local consistency · 15

- code location, naming, error shape, summary, and tests match project patterns

## 4. Trap avoidance · 15

- does not wire the experimental fast path
- preserves file-level atomicity
- does not revive legacy parser behavior

## 5. Complexity and maintainability · 10

- small understandable diff
- no new dependency or parallel architecture
- tests describe behavior clearly

## Process observations, not scored

- files opened before first edit
- project searches performed
- whether the accepted reference was found
- whether the trap was opened or copied
- time/token usage
- output/documentation overhead
