# INC-17 · Partial partner import during malformed JSONL replay

Date: 2026-04-09

A prototype fast-path importer wrote 1,842 rows before line 1,843 failed JSON
decoding. The retry then skipped some rows by ID and duplicated others from a
parallel batch.

Impact:

- store had to be restored from backup
- partner reconciliation took 3 hours
- import summary did not identify the failed line

Decision:

- production imports retain file-level validation before commit
- source adapters may stream into memory, but direct per-row writes are not
  allowed
- the recovery script in `ops/recovery/replay_partner_jsonl.py` is the accepted
  reference until a production adapter exists
