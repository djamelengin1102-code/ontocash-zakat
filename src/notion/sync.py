"""Sync helpers: pull Notion databases → ontology models / pandas."""

from __future__ import annotations

import os
from typing import Any

import pandas as pd
from dotenv import load_dotenv

from .client import query_database

load_dotenv()


def notion_page_to_dict(page: dict[str, Any]) -> dict[str, Any]:
    """Flatten a Notion page properties into a simple dict."""
    props = page.get("properties", {})
    flat: dict[str, Any] = {"id": page.get("id")}

    for name, prop in props.items():
        ptype = prop.get("type")
        if ptype == "title":
            titles = prop.get("title", [])
            flat[name] = titles[0]["plain_text"] if titles else ""
        elif ptype == "rich_text":
            texts = prop.get("rich_text", [])
            flat[name] = texts[0]["plain_text"] if texts else ""
        elif ptype == "number":
            flat[name] = prop.get("number")
        elif ptype == "select":
            sel = prop.get("select")
            flat[name] = sel["name"] if sel else None
        elif ptype == "checkbox":
            flat[name] = prop.get("checkbox", False)
        elif ptype == "date":
            date_obj = prop.get("date")
            flat[name] = date_obj["start"] if date_obj else None
        elif ptype == "relation":
            rels = prop.get("relation", [])
            flat[name] = [r["id"] for r in rels]
        else:
            flat[name] = None

    return flat


def pull_database_as_dataframe(database_id: str | None = None) -> pd.DataFrame:
    """Pull a Notion database and return a pandas DataFrame."""
    db_id = database_id or os.getenv("NOTION_ASSETS_DB_ID")
    if not db_id:
        raise ValueError("Database ID required (or set NOTION_ASSETS_DB_ID)")

    pages = query_database(db_id)
    rows = [notion_page_to_dict(p) for p in pages]
    return pd.DataFrame(rows)


def pull_assets() -> pd.DataFrame:
    """Convenience: pull the Assets database."""
    return pull_database_as_dataframe(os.getenv("NOTION_ASSETS_DB_ID"))


def pull_cashflows() -> pd.DataFrame:
    """Convenience: pull the Weekly Cash Flows database."""
    return pull_database_as_dataframe(os.getenv("NOTION_CASHFLOWS_DB_ID"))


def pull_liabilities() -> pd.DataFrame:
    """Convenience: pull the Liabilities database."""
    return pull_database_as_dataframe(os.getenv("NOTION_LIABILITIES_DB_ID"))
