"""Annual Zakat assessment pipeline."""

from __future__ import annotations

from decimal import Decimal

from src.models.core import Asset, AssetCategory, Liability, CalendarType
from src.notion.sync import pull_assets, pull_liabilities
from src.zakat.calculator import calculate_zakat


def _map_category(raw: str | None) -> AssetCategory:
    if not raw:
        return AssetCategory.OTHER
    key = str(raw).strip().upper().replace(" ", "_")
    mapping = {
        "CASH_LIQUIDITY": AssetCategory.CASH_LIQUIDITY,
        "TRADE_GOODS": AssetCategory.TRADE_GOODS,
        "RECEIVABLES_GOOD": AssetCategory.RECEIVABLES_GOOD,
        "FIXED_ASSETS": AssetCategory.FIXED_ASSETS,
        "FIXED_ASSET": AssetCategory.FIXED_ASSETS,
    }
    return mapping.get(key, AssetCategory.OTHER)


def run_annual_zakat(
    nisab: Decimal = Decimal("0"),
    calendar_type: CalendarType = CalendarType.LUNAR,
) -> dict:
    """
    Full annual Zakat run:
    1. Pull assets & liabilities from Notion
    2. Map to ontology models
    3. Calculate Zakat (2.5% lunar / 2.577% solar)
    """
    assets_df = pull_assets()
    liabilities_df = pull_liabilities()

    assets: list[Asset] = []
    if not assets_df.empty:
        for _, row in assets_df.iterrows():
            assets.append(
                Asset(
                    id=str(row.get("id", "")),
                    name=str(row.get("Name", row.get("name", "Unknown"))),
                    value=Decimal(str(row.get("Value", row.get("value", 0)) or 0)),
                    is_zakatable=bool(row.get("Is Zakatable", row.get("is_zakatable", True))),
                    category=_map_category(row.get("Category")),
                )
            )

    liabilities: list[Liability] = []
    if not liabilities_df.empty:
        for _, row in liabilities_df.iterrows():
            liabilities.append(
                Liability(
                    id=str(row.get("id", "")),
                    name=str(row.get("Name", row.get("name", "Unknown"))),
                    amount=Decimal(str(row.get("Amount", row.get("amount", 0)) or 0)),
                    is_current=bool(row.get("Is Current", True)),
                    is_deductible_for_zakat=bool(
                        row.get("Deductible for Zakat", row.get("is_deductible_for_zakat", True))
                    ),
                )
            )

    result = calculate_zakat(
        assets,
        liabilities,
        nisab=nisab,
        calendar_type=calendar_type,
    )
    result["assets_count"] = len(assets)
    result["liabilities_count"] = len(liabilities)
    return result
