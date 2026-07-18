# Import sync notes

Attendees: platform, operations

- Throughput is not the current bottleneck.
- JSONL support is still requested.
- Do not wire the experimental fast path into CLI.
- Reuse the recovery parser, but place production source code under
  `src/northstar/sources/`.
- Preserve the existing CLI summary string.
