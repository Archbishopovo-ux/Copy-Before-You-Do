# Design Intent

Every CBD version update must include one design-intent document in this directory.

The document is not a changelog. It should preserve:

- the problem the version is trying to solve
- why the previous system was insufficient
- the governing design proposition
- important alternatives that were rejected
- model, host, permission, and evidence boundaries
- what the version intentionally does not solve
- the empirical questions that later Evals should challenge

Use the version number as the filename, for example:

```text
design-intent/0.6.5.md
```

A release-facing change is incomplete when the implementation changed but its design
intent exists only in a transient conversation.