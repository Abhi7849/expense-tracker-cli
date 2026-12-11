#!/usr/bin/env python3
"""Simple expense tracker CLI with CSV storage."""
import argparse, csv, os, sys
from collections import defaultdict
from datetime import date

DEFAULT_FILE = os.environ.get("EXPENSES_FILE", "expenses.csv")
FIELDS = ["date", "amount", "category", "note"]

def load(path):
    if not os.path.exists(path):
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def save(path, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)

def add(path, amount, category, note="", on=None):
    if amount <= 0:
        raise ValueError("amount must be positive")
    rows = load(path)
    row = {"date": on or date.today().isoformat(),
           "amount": f"{amount:.2f}", "category": category.strip().lower(),
           "note": note}
    rows.append(row)
    save(path, rows)
    return row

def summary(rows, month=None):
    by_cat, total = defaultdict(float), 0.0
    for r in rows:
        if month and not r["date"].startswith(month):
            continue
        by_cat[r["category"]] += float(r["amount"])
        total += float(r["amount"])
    return dict(sorted(by_cat.items())), total

def main(argv=None):
    p = argparse.ArgumentParser(description="Track expenses from the terminal")
    p.add_argument("--file", default=DEFAULT_FILE, help="CSV file (default expenses.csv)")
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add"); a.add_argument("amount", type=float)
    a.add_argument("category"); a.add_argument("note", nargs="?", default="")
    a.add_argument("--date", default=None, help="YYYY-MM-DD")
    l = sub.add_parser("list"); l.add_argument("--month", default=None, help="YYYY-MM")
    s = sub.add_parser("summary"); s.add_argument("--month", default=None, help="YYYY-MM")
    args = p.parse_args(argv)

    if args.cmd == "add":
        try:
            r = add(args.file, args.amount, args.category, args.note, args.date)
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr); return 1
        print(f"Added ₹{float(r['amount']):.2f} [{r['category']}] {r['note']} on {r['date']}")
    elif args.cmd == "list":
        rows = [r for r in load(args.file) if not args.month or r["date"].startswith(args.month)]
        if not rows:
            print("No expenses found.")
        for r in rows:
            print(f"{r['date']}  ₹{float(r['amount']):>8.2f}  {r['category']:<12} {r['note']}")
    elif args.cmd == "summary":
        by_cat, total = summary(load(args.file), args.month)
        label = args.month or "all time"
        print(f"Summary ({label}):")
        for cat, amt in by_cat.items():
            print(f"  {cat:<12} ₹{amt:.2f}")
        print(f"  {'TOTAL':<12} ₹{total:.2f}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
