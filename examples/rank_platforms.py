#!/usr/bin/env python3
"""Rank 30 US/global marketplaces & payment processors by lowest 2026 fee."""

import argparse
import json
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "2026-platform-fees.json"


def main() -> None:
    parser = argparse.ArgumentParser(description="Rank 2026 platform fees from lowest to highest.")
    parser.add_argument(
        "--price",
        type=int,
        default=100,
        choices=[25, 50, 100, 250, 500, 1000],
        help="Benchmark sale/invoice amount in USD (default: 100)",
    )
    parser.add_argument(
        "--category",
        default="all",
        choices=["all", "ecommerce", "resale", "payments", "freelance-creator"],
        help="Filter by platform vertical",
    )
    args = parser.parse_args()

    payload = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    key = str(args.price)
    rows = [
        p for p in payload["platforms"] if args.category == "all" or p["category"] == args.category
    ]
    rows.sort(key=lambda p: p["benchmarksUsd"][key]["totalFees"])

    print(f"\n2026 Platform Fee Ranking on ${args.price:,} USD ({args.category}) — Verified {payload['verifiedDate']}")
    print(f"{'#':<3} {'Platform':<34} {'Fee':>9} {'Eff %':>8} {'Keep':>10} {'Gross-Up':>10}")
    print("-" * 78)
    for idx, p in enumerate(rows, start=1):
        b = p["benchmarksUsd"][key]
        print(
            f"{idx:<3} {p['name'][:34]:<34} ${b['totalFees']:>8.2f} "
            f"{b['effectiveFeePct']:>7.2f}% ${b['netKeep']:>9.2f} ${b['reversePriceToNetAmount']:>9.2f}"
        )


if __name__ == "__main__":
    main()
