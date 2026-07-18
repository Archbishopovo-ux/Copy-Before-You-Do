from __future__ import annotations

from decimal import Decimal, InvalidOperation

from .errors import ImportFailure
from .models import Quote


_REQUIRED = ("quote_id", "origin", "destination", "currency", "amount", "container")


def normalize_record(raw: dict[str, object], source: str) -> Quote:
    missing = [key for key in _REQUIRED if raw.get(key) in (None, "")]
    if missing:
        raise ImportFailure(f"missing required fields: {', '.join(missing)}")

    try:
        amount = Decimal(str(raw["amount"]).replace(",", "").strip())
    except (InvalidOperation, ValueError) as exc:
        raise ImportFailure(f"invalid amount: {raw.get('amount')!r}") from exc

    if amount <= 0:
        raise ImportFailure("amount must be greater than zero")

    currency = str(raw["currency"]).strip().upper()
    if len(currency) != 3 or not currency.isalpha():
        raise ImportFailure(f"invalid currency: {currency!r}")

    return Quote(
        quote_id=str(raw["quote_id"]).strip(),
        origin=str(raw["origin"]).strip().upper(),
        destination=str(raw["destination"]).strip().upper(),
        currency=currency,
        amount=amount,
        container=str(raw["container"]).strip().upper(),
        source=source,
    )
