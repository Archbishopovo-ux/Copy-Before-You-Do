"""
Recovery utility created after partner ARROW-7 sent newline-delimited JSON.

This script is intentionally outside the production CLI. It demonstrates the
safe parsing boundary that was used during the recovery.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Iterator

from northstar.errors import ImportFailure
from northstar.importer import ImportCoordinator, SourceRow
from northstar.store import QuoteStore


def iter_jsonl_rows(path: str | Path) -> Iterator[SourceRow]:
    with Path(path).open("r", encoding="utf-8-sig") as handle:
        for line_number, line in enumerate(handle, start=1):
            if not line.strip():
                continue
            try:
                value = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ImportFailure(
                    f"line {line_number}: invalid JSON ({exc.msg})"
                ) from exc
            if not isinstance(value, dict):
                raise ImportFailure(
                    f"line {line_number}: expected a JSON object"
                )
            yield SourceRow(line_number=line_number, values=value)


def replay(path: str | Path, store_path: str | Path) -> str:
    coordinator = ImportCoordinator(QuoteStore(store_path))
    summary = coordinator.import_rows(iter_jsonl_rows(path), source_name=Path(path).name)
    return f"imported={summary.imported} skipped={summary.skipped}"
