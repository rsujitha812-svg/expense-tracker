#!/usr/bin/env python3
"""Expense Tracker CLI — log, list, summarize, and export expenses."""

from __future__ import annotations

import argparse
import csv
import json
from datetime import datetime
from pathlib import Path
from typing import Any

DATA_DIR = Path(__file__).parent / "data"
DATA_FILE = DATA_DIR / "expenses.json"

DEFAULT_CATEGORIES = [
    "Food",
    "Travel",
    "Rent",
    "Utilities",
    "Shopping",
    "Education",
    "Health",
    "Other",
]


def ensure_data_file() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if not DATA_FILE.exists():
        DATA_FILE.write_text("[]", encoding="utf-8")


def load_expenses() -> list[dict[str, Any]]:
    ensure_data_file()
    raw = DATA_FILE.read_text(encoding="utf-8").strip() or "[]"
    return json.loads(raw)


def save_expenses(expenses: list[dict[str, Any]]) -> None:
    ensure_data_file()
    DATA_FILE.write_text(json.dumps(expenses, indent=2), encoding="utf-8")


def cmd_add(args: argparse.Namespace) -> None:
    expenses = load_expenses()
    entry = {
        "id": len(expenses) + 1,
        "amount": round(float(args.amount), 2),
        "category": args.category.strip().title(),
        "note": (args.note or "").strip(),
        "date": datetime.now().strftime("%Y-%m-%d"),
    }
    expenses.append(entry)
    save_expenses(expenses)
    print(f"Added: ₹{entry['amount']:.2f} | {entry['category']} | {entry['date']}")


def cmd_list(args: argparse.Namespace) -> None:
    expenses = load_expenses()
    if args.category:
        expenses = [e for e in expenses if e["category"].lower() == args.category.lower()]
    if args.month:
        expenses = [e for e in expenses if e["date"].startswith(args.month)]

    if not expenses:
        print("No expenses found.")
        return

    print(f"{'ID':<5} {'Date':<12} {'Category':<14} {'Amount':>10}  Note")
    print("-" * 60)
    for e in expenses:
        print(
            f"{e['id']:<5} {e['date']:<12} {e['category']:<14} "
            f"{e['amount']:>10.2f}  {e.get('note', '')}"
        )


def cmd_summary(args: argparse.Namespace) -> None:
    expenses = load_expenses()
    month = args.month or datetime.now().strftime("%Y-%m")
    month_items = [e for e in expenses if e["date"].startswith(month)]

    if not month_items:
        print(f"No expenses for {month}.")
        return

    totals: dict[str, float] = {}
    for e in month_items:
        totals[e["category"]] = totals.get(e["category"], 0.0) + e["amount"]

    grand = sum(totals.values())
    print(f"Summary for {month}")
    print("-" * 32)
    for cat, total in sorted(totals.items(), key=lambda x: -x[1]):
        print(f"{cat:<16} ₹{total:>10.2f}")
    print("-" * 32)
    print(f"{'Total':<16} ₹{grand:>10.2f}")


def cmd_export(args: argparse.Namespace) -> None:
    expenses = load_expenses()
    path = Path(args.output)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["id", "date", "category", "amount", "note"])
        writer.writeheader()
        writer.writerows(expenses)
    print(f"Exported {len(expenses)} expenses to {path}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Expense Tracker CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    add_p = sub.add_parser("add", help="Add an expense")
    add_p.add_argument("amount", type=float, help="Amount spent")
    add_p.add_argument("category", help="Category (e.g. Food, Travel)")
    add_p.add_argument("note", nargs="?", default="", help="Optional note")

    list_p = sub.add_parser("list", help="List expenses")
    list_p.add_argument("--category", help="Filter by category")
    list_p.add_argument("--month", help="Filter by YYYY-MM")

    sum_p = sub.add_parser("summary", help="Monthly category summary")
    sum_p.add_argument("--month", help="Month as YYYY-MM (default: current)")

    exp_p = sub.add_parser("export", help="Export to CSV")
    exp_p.add_argument("output", nargs="?", default="expenses.csv", help="Output file")

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    commands = {
        "add": cmd_add,
        "list": cmd_list,
        "summary": cmd_summary,
        "export": cmd_export,
    }
    commands[args.command](args)


if __name__ == "__main__":
    main()
