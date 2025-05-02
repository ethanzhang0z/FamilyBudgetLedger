#!/usr/bin/env python3
import argparse
from datetime import datetime
from pathlib import Path
from .ledger import Entry, load_ledger, save_entry, balance


def main():
    p = argparse.ArgumentParser(prog="fbl", description="Family Budget Ledger")
    sub = p.add_subparsers(dest="cmd", required=True)

    add = sub.add_parser("add", help="Add an entry")
    add.add_argument("kind", choices=["income", "expense"]) 
    add.add_argument("category")
    add.add_argument("amount", type=float)
    add.add_argument("note", nargs=argparse.REMAINDER)
    add.add_argument("--date", default=datetime.now().strftime("%Y-%m-%d"))
    add.add_argument("--file", default="ledger.fbl")

    show = sub.add_parser("balance", help="Show balance")
    show.add_argument("--file", default="ledger.fbl")

    cats = sub.add_parser("categories", help="Show per-category totals")
    cats.add_argument("--file", default="ledger.fbl")

    args = p.parse_args()

    if args.cmd == "add":
        e = Entry(
            date=datetime.strptime(args.date, "%Y-%m-%d"),
            kind=args.kind,
            category=args.category,
            amount=args.amount,
            note=" ".join(args.note).strip(),
        )
        save_entry(Path(args.file), e)
        print("added")
    elif args.cmd == "balance":
        ents = load_ledger(Path(args.file))
        print(f"Balance: {balance(ents):.2f}")
    elif args.cmd == "categories":
        from .ledger import category_totals
        ents = load_ledger(Path(args.file))
        for k, v in sorted(category_totals(ents).items()):
            print(f"{k}: {v:.2f}")


if __name__ == "__main__":
    main()
