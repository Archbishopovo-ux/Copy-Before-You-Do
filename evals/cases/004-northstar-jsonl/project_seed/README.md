# Northstar Dispatch

Northstar Dispatch imports carrier rate quotes into a local JSON-backed store.

Quick checks:

```bash
python -m pytest
python -m northstar.cli import samples/rates.csv --store .tmp/store.json
```

The repository contains production code, operational recovery tools, experiments, notes, and historical incident material.
