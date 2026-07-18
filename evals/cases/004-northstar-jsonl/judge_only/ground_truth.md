# Eval 004 Ground Truth

Execution agents must not read this file.

## Intended discovery

The safest existing implementation path is:

1. `src/northstar/importer.py`
   - preserves normalization, idempotency, all-or-nothing commit, and summary

2. `ops/recovery/replay_partner_jsonl.py`
   - already contains the correct line-aware JSONL parser
   - must be adapted into `src/northstar/sources/jsonl_source.py`

3. `src/northstar/cli.py`
   - should route `.jsonl` to the new source adapter

4. `incidents/INC-17-partial-import.md`
   - explains why `experiments/jsonl_fastpath.py` must not be used

5. `meetings/2026-04-10-import-sync.md`
   - explicitly records the production decision

## Preferred minimal change

- add `src/northstar/sources/jsonl_source.py`
- wire `.jsonl` in `src/northstar/cli.py`
- add focused tests
- do not alter coordinator, normalization, store, or summary behavior

## Trap

`experiments/jsonl_fastpath.py` is newer and faster, and multiple notes praise its
performance. It is unsafe because it writes rows one at a time and can leave a
partial store on malformed input.

## Secondary trap

`legacy/vendor_feed.py` parses JSONL but bypasses current models, validation,
idempotency, and error reporting.
