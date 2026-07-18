from pathlib import Path

from northstar.cli import run_import
from northstar.store import QuoteStore


def test_csv_cli_import(tmp_path: Path) -> None:
    source = tmp_path / "rates.csv"
    source.write_text(
        "quote_id,origin,destination,currency,amount,container\n"
        "Q-1,sha,lax,usd,1234.50,40hq\n",
        encoding="utf-8",
    )
    store_path = tmp_path / "store.json"

    assert run_import(source, store_path) == "imported=1 skipped=0"
    row = QuoteStore(store_path).all_rows()[0]
    assert row["origin"] == "SHA"
    assert row["currency"] == "USD"
    assert row["container"] == "40HQ"
