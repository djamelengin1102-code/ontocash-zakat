"""Export Notion financial tables to CSV."""

from __future__ import annotations

import argparse
from pathlib import Path

from src.notion.sync import pull_assets, pull_cashflows, pull_liabilities


def main() -> None:
    parser = argparse.ArgumentParser(description="Export OntoCash Notion tables to CSV")
    parser.add_argument("--out", default="exports", help="Output directory")
    args = parser.parse_args()

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    print("Pulling Assets...")
    assets = pull_assets()
    assets.to_csv(out_dir / "assets.csv", index=False)
    print(f"  → {len(assets)} rows")

    print("Pulling Cash Flows...")
    cashflows = pull_cashflows()
    cashflows.to_csv(out_dir / "cashflows.csv", index=False)
    print(f"  → {len(cashflows)} rows")

    print("Pulling Liabilities...")
    liabilities = pull_liabilities()
    liabilities.to_csv(out_dir / "liabilities.csv", index=False)
    print(f"  → {len(liabilities)} rows")

    print(f"\nDone. Files saved under {out_dir}/")


if __name__ == "__main__":
    main()
