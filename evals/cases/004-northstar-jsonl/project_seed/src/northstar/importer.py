from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

from .errors import ImportFailure
from .normalization import normalize_record
from .store import QuoteStore


@dataclass(frozen=True)
class SourceRow:
    line_number: int
    values: dict[str, object]


@dataclass(frozen=True)
class ImportSummary:
    imported: int
    skipped: int


class ImportCoordinator:
    """
    Normalize and validate the complete input before committing any rows.

    This all-or-nothing boundary is intentional: malformed files must never
    leave a partially imported store.
    """

    def __init__(self, store: QuoteStore):
        self.store = store

    def import_rows(self, rows: Iterable[SourceRow], source_name: str) -> ImportSummary:
        existing = self.store.existing_ids()
        pending_ids: set[str] = set()
        pending = []
        skipped = 0

        for row in rows:
            try:
                quote = normalize_record(row.values, source=source_name)
            except ImportFailure as exc:
                raise ImportFailure(f"line {row.line_number}: {exc}") from exc

            if quote.quote_id in existing or quote.quote_id in pending_ids:
                skipped += 1
                continue

            pending_ids.add(quote.quote_id)
            pending.append(quote)

        self.store.append_many(pending)
        return ImportSummary(imported=len(pending), skipped=skipped)
