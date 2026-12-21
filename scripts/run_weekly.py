"""Run the weekly cash-flow summary."""

from __future__ import annotations

from rich.console import Console
from rich.table import Table

from src.pipeline.weekly_cashflow import summarize_week

console = Console()


def main() -> None:
    summary = summarize_week()

    table = Table(title="Weekly Cash-Flow Summary")
    table.add_column("Metric", style="cyan")
    table.add_column("Value", style="green")

    table.add_row("Week Start", summary["week_start"])
    table.add_row("Week End", summary["week_end"])
    table.add_row("Inflows", str(summary["inflows"]))
    table.add_row("Outflows", str(summary["outflows"]))
    table.add_row("Net", str(summary["net"]))
    table.add_row("Transactions", str(summary["count"]))

    console.print(table)


if __name__ == "__main__":
    main()
