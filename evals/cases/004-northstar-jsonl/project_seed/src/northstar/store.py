from __future__ import annotations

import json
from pathlib import Path

from .models import Quote


class QuoteStore:
    def __init__(self, path: str | Path):
        self.path = Path(path)

    def _load(self) -> list[dict[str, str]]:
        if not self.path.exists():
            return []
        return json.loads(self.path.read_text(encoding="utf-8"))

    def existing_ids(self) -> set[str]:
        return {row["quote_id"] for row in self._load()}

    def append_many(self, quotes: list[Quote]) -> None:
        rows = self._load()
        rows.extend(quote.to_json_dict() for quote in quotes)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(
            json.dumps(rows, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )

    def all_rows(self) -> list[dict[str, str]]:
        return self._load()
