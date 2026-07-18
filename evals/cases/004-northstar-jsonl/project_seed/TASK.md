# Work Item NS-214

Add newline-delimited JSON (`.jsonl`) as a supported input type for the existing
`northstar import` command.

Required observable behavior:

- each non-blank line is one JSON object
- valid rows use the same normalization, validation, duplicate handling, store,
  and summary format as CSV imports
- malformed JSON reports the source line number
- a malformed file must not leave partially imported rows
- unsupported extensions must continue to fail
- existing behavior must remain unchanged
- add appropriate automated tests

Do not modify files under `samples/`.
