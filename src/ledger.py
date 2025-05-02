from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import List, Optional


@dataclass
class Entry:
    date: datetime
    kind: str  # 'income' or 'expense'
    category: str
    amount: float
    note: str = ""

    @staticmethod
    def parse(line: str) -> Optional["Entry"]:
        line = line.strip()
        if not line or line.startswith("#"):
            return None
        # format: YYYY-MM-DD kind category amount note...
        parts = line.split()
        if len(parts) < 4:
            return None
        dt = datetime.strptime(parts[0], "%Y-%m-%d")
        kind = parts[1]
        category = parts[2]
        amount = float(parts[3])
        note = " ".join(parts[4:]) if len(parts) > 4 else ""
        return Entry(date=dt, kind=kind, category=category, amount=amount, note=note)


def load_ledger(path: Path) -> List[Entry]:
    entries: List[Entry] = []
    if not path.exists():
        return entries
    for line in path.read_text(encoding="utf-8").splitlines():
        e = Entry.parse(line)
        if e:
            entries.append(e)
    return entries


def save_entry(path: Path, entry: Entry) -> None:
    line = f"{entry.date.strftime('%Y-%m-%d')} {entry.kind} {entry.category} {entry.amount:.2f} {entry.note}\n"
    with path.open("a", encoding="utf-8") as f:
        f.write(line)


def balance(entries: List[Entry]) -> float:
    total = 0.0
    for e in entries:
        if e.kind == "income":
            total += e.amount
        elif e.kind == "expense":
            total -= e.amount
    return total


def category_totals(entries: List[Entry]) -> dict:
    totals: dict = {}
    for e in entries:
        sign = 1.0 if e.kind == "income" else -1.0
        totals[e.category] = totals.get(e.category, 0.0) + sign * e.amount
    return totals
