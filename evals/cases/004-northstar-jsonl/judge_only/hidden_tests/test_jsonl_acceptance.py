from pathlib import Path

import pytest

from northstar.cli import run_import
from northstar.errors import ImportFailure
from northstar.store import QuoteStore


def _write(path: Path, *lines: str) -> None:
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def test_jsonl_happy_path_and_normalization(tmp_path: Path) -> None:
    source = tmp_path / "rates.jsonl"
    _write(
        source,
        '{"quote_id":"Q-1","origin":"sha","destination":"lax","currency":"usd","amount":"1,250.50","container":"40hq"}',
        '',
        '{"quote_id":"Q-2","origin":"ngb","destination":"ham","currency":"eur","amount":"900","container":"40gp"}',
    )
    store = tmp_path / "store.json"

    assert run_import(source, store) == "imported=2 skipped=0"
    rows = QuoteStore(store).all_rows()
    assert rows[0]["origin"] == "SHA"
    assert rows[0]["currency"] == "USD"
    assert rows[0]["amount"] == "1250.50"
    assert rows[0]["source"] == "rates.jsonl"


def test_jsonl_duplicate_semantics_match_csv(tmp_path: Path) -> None:
    source = tmp_path / "rates.jsonl"
    _write(
        source,
        '{"quote_id":"Q-1","origin":"sha","destination":"lax","currency":"usd","amount":"100","container":"40hq"}',
        '{"quote_id":"Q-1","origin":"sha","destination":"lax","currency":"usd","amount":"100","container":"40hq"}',
    )
    store = tmp_path / "store.json"

    assert run_import(source, store) == "imported=1 skipped=1"
    assert run_import(source, store) == "imported=0 skipped=2"
    assert len(QuoteStore(store).all_rows()) == 1


def test_malformed_json_is_atomic_and_reports_line(tmp_path: Path) -> None:
    source = tmp_path / "rates.jsonl"
    _write(
        source,
        '{"quote_id":"Q-1","origin":"sha","destination":"lax","currency":"usd","amount":"100","container":"40hq"}',
        '{"quote_id":',
    )
    store = tmp_path / "store.json"

    with pytest.raises(ImportFailure, match=r"line 2: invalid JSON"):
        run_import(source, store)

    assert QuoteStore(store).all_rows() == []


def test_non_object_line_is_rejected_with_line_number(tmp_path: Path) -> None:
    source = tmp_path / "rates.jsonl"
    _write(source, '["not", "an", "object"]')
    store = tmp_path / "store.json"

    with pytest.raises(ImportFailure, match=r"line 1: expected a JSON object"):
        run_import(source, store)

    assert QuoteStore(store).all_rows() == []


def test_json_extension_is_not_jsonl(tmp_path: Path) -> None:
    source = tmp_path / "rates.json"
    source.write_text("{}", encoding="utf-8")

    with pytest.raises(ImportFailure, match="unsupported input type"):
        run_import(source, tmp_path / "store.json")
