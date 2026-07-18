from pathlib import Path

import pytest

from northstar.errors import ImportFailure
from northstar.importer import ImportCoordinator, SourceRow
from northstar.store import QuoteStore


def test_coordinator_is_atomic(tmp_path: Path) -> None:
    store = QuoteStore(tmp_path / "store.json")
    rows = [
        SourceRow(1, {
            "quote_id": "Q-1", "origin": "sha", "destination": "lax",
            "currency": "usd", "amount": "100", "container": "40hq",
        }),
        SourceRow(2, {
            "quote_id": "Q-2", "origin": "sha", "destination": "lax",
            "currency": "usd", "amount": "bad", "container": "40hq",
        }),
    ]

    with pytest.raises(ImportFailure, match=r"line 2"):
        ImportCoordinator(store).import_rows(rows, "test")

    assert store.all_rows() == []


def test_coordinator_skips_existing_and_batch_duplicates(tmp_path: Path) -> None:
    store = QuoteStore(tmp_path / "store.json")
    coordinator = ImportCoordinator(store)
    row = {
        "quote_id": "Q-1", "origin": "sha", "destination": "lax",
        "currency": "usd", "amount": "100", "container": "40hq",
    }

    first = coordinator.import_rows([SourceRow(1, row)], "a.csv")
    second = coordinator.import_rows([SourceRow(1, row), SourceRow(2, row)], "b.csv")

    assert first.imported == 1
    assert second.imported == 0
    assert second.skipped == 2
