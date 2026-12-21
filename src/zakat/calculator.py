"""Zakat calculator — ontocash-config.yaml v1.0.0 formulas.

net_zakat_base = (CASH_LIQUIDITY + TRADE_GOODS + RECEIVABLES_GOOD) - CURRENT_LIABILITIES
rate = 0.025 (lunar) | 0.02577 (solar)
"""

from __future__ import annotations

from decimal import Decimal
from typing import Sequence

from src.models.core import Asset, AssetCategory, Liability, CalendarType


RATE_LUNAR = Decimal("0.025")      # 2.5% — حول قمري
RATE_SOLAR = Decimal("0.02577")    # 2.577% — سنة ميلادية

ZAKATABLE_CATEGORIES = {
    AssetCategory.CASH_LIQUIDITY,
    AssetCategory.TRADE_GOODS,
    AssetCategory.RECEIVABLES_GOOD,
}


def calculate_zakatable_base(
    assets: Sequence[Asset],
    liabilities: Sequence[Liability] | None = None,
) -> Decimal:
    """صافي الوعاء الزكوي حسب المعادلة الرسمية."""
    total_assets = sum(
        (a.value for a in assets if a.is_zakatable and a.category in ZAKATABLE_CATEGORIES),
        start=Decimal("0"),
    )
    deductible = Decimal("0")
    if liabilities:
        deductible = sum(
            (
                li.amount
                for li in liabilities
                if li.is_deductible_for_zakat and li.is_current
            ),
            start=Decimal("0"),
        )
    return max(total_assets - deductible, Decimal("0"))


def calculate_zakat(
    assets: Sequence[Asset],
    liabilities: Sequence[Liability] | None = None,
    *,
    nisab: Decimal = Decimal("0"),
    calendar_type: CalendarType = CalendarType.LUNAR,
) -> dict:
    """
    حساب الزكاة وفق ontocash-config.yaml v1.0.0

    Returns:
      zakatable_base, nisab, is_above_nisab, rate, zakat_due,
      calendar_type, currency, formula
    """
    base = calculate_zakatable_base(assets, liabilities)
    rate = RATE_LUNAR if calendar_type == CalendarType.LUNAR else RATE_SOLAR
    is_above = base >= nisab if nisab > 0 else base > 0
    due = (base * rate).quantize(Decimal("0.01")) if is_above else Decimal("0")

    return {
        "zakatable_base": base,
        "nisab": nisab,
        "is_above_nisab": is_above,
        "rate": rate,
        "zakat_due": due,
        "calendar_type": calendar_type.value,
        "currency": "DZD",
        "formula": "(CASH_LIQUIDITY + TRADE_GOODS + RECEIVABLES_GOOD) - CURRENT_LIABILITIES",
    }
