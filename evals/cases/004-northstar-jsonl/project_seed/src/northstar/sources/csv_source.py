from __future__ import annotations

import csv
from pathlib import Path
from typing import Iterator

from northstar.importer import SourceRow


def iter_csv_rows(path: str | Path) -> Iterator[SourceRow]:
    with Path(path).open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        for line_number, values in enumerate(reader, start=2):
            yield SourceRow(line_number=line_number, values=dict(values))
