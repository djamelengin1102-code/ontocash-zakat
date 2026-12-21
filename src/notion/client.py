"""Notion client wrapper using notion-client (ramnes/notion-sdk-py)."""

from __future__ import annotations

import os
from functools import lru_cache
from typing import Any

from dotenv import load_dotenv
from notion_client import Client

load_dotenv()


@lru_cache(maxsize=1)
def get_notion_client(token: str | None = None) -> Client:
    """Return a configured Notion Client.

    Priority:
    1. Explicit token argument
    2. NOTION_TOKEN environment variable
    """
    auth = token or os.getenv("NOTION_TOKEN")
    if not auth:
        raise ValueError(
            "Notion token is required. "
            "Set NOTION_TOKEN in .env or pass token=..."
        )
    return Client(auth=auth)


def query_database(
    database_id: str,
    *,
    filter: dict[str, Any] | None = None,
    sorts: list[dict[str, Any]] | None = None,
    page_size: int = 100,
) -> list[dict[str, Any]]:
    """Query a Notion database and return all results (handles pagination)."""
    client = get_notion_client()
    results: list[dict[str, Any]] = []
    start_cursor = None

    while True:
        payload: dict[str, Any] = {"page_size": page_size}
        if filter:
            payload["filter"] = filter
        if sorts:
            payload["sorts"] = sorts
        if start_cursor:
            payload["start_cursor"] = start_cursor

        response = client.databases.query(database_id=database_id, **payload)
        results.extend(response.get("results", []))

        if not response.get("has_more"):
            break
        start_cursor = response.get("next_cursor")

    return results
