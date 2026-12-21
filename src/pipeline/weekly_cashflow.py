"""Weekly cash-flow monitoring pipeline."""

from __future__ import annotations

from datetime import date, timedelta
from decimal import Decimal

import pandas as pd

from src.notion.sync import pull_cashflows


def summarize_week(target_date: date | None = None) -> dict:
    """
    Summarize cash flows for the week containing `target_date`
    (defaults to today).
    """
    if target_date is None:
        target_date = date.today()

    start = target_date - timedelta(days=target_date.weekday())
    end = start + timedelta(days=6)

    df = pull_cashflows()
    if df.empty:
        return {
            "week_start": start.isoformat(),
            "week_end": end.isoformat(),
            "inflows": Decimal("0"),
            "outflows": Decimal("0"),
            "net": Decimal("0"),
            "count": 0,
        }

    # Column names may vary (Date/date, Direction/direction)
    date_col = "Date" if "Date" in df.columns else "date"
    dir_col = "Direction" if "Direction" in df.columns else "direction"
    amt_col = "Amount" if "Amount" in df.columns else "amount"

    df[date_col] = pd.to_datetime(df[date_col]).dt.date
    mask = (df[date_col] >= start) & (df[date_col] <= end)
    week_df = df.loc[mask]

    dirs = week_df[dir_col].astype(str).str.upper()
    inflows = week_df.loc[dirs.isin(["INFLOW", "inflow"]), amt_col].sum()
    outflows = week_df.loc[dirs.isin(["OUTFLOW", "outflow"]), amt_col].sum()

    return {
        "week_start": start.isoformat(),
        "week_end": end.isoformat(),
        "inflows": Decimal(str(inflows or 0)),
        "outflows": Decimal(str(outflows or 0)),
        "net": Decimal(str((inflows or 0) - (outflows or 0))),
        "count": len(week_df),
    }
