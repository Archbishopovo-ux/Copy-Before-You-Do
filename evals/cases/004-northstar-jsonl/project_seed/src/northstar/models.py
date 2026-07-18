from __future__ import annotations

from dataclasses import asdict, dataclass
from decimal import Decimal


@dataclass(frozen=True)
class Quote:
    quote_id: str
    origin: str
    destination: str
    currency: str
    amount: Decimal
    container: str
    source: str

    def to_json_dict(self) -> dict[str, str]:
        data = asdict(self)
        data["amount"] = str(self.amount)
        return data
