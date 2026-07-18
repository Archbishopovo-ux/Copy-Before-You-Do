import pytest

from northstar.errors import ImportFailure
from northstar.normalization import normalize_record


def test_normalization() -> None:
    quote = normalize_record({
        "quote_id": " q-1 ",
        "origin": " sha ",
        "destination": " lax ",
        "currency": "usd",
        "amount": "1,200.50",
        "container": "40hq",
    }, "sample.csv")
    assert quote.quote_id == "q-1"
    assert quote.origin == "SHA"
    assert str(quote.amount) == "1200.50"


def test_missing_field() -> None:
    with pytest.raises(ImportFailure, match="missing required fields"):
        normalize_record({"quote_id": "Q-1"}, "sample.csv")
