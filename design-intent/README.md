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

Use the version number as the filename.

## Current documents

- [`0.6.3.md`](0.6.3.md): installation is not adaptation; CBD must actively guide one real first use
- [`0.6.4.md`](0.6.4.md): external capabilities may fill one clear gap without being absorbed into CBD
- [`0.6.5.md`](0.6.5.md): preserve future-return signals and create quiet evidence-bearing automations only when justified

A release-facing change is incomplete when the implementation changed but its design
intent exists only in a transient conversation.
