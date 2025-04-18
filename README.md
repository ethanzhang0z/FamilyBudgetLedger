# FamilyBudgetLedger

A small solo project to track family budgets and expenses in a flat-file ledger with simple CLI helpers. The goal is to iterate like a real side project: tiny steps, handwritten utilities, and notes along the way.

Planned pieces:
- Plain-text ledger format (`.fbl`) for portability
- Minimal CLI to add expenses/income, list balances
- CSV import/export for quick edits
- Rough tests and notes; no builds required

Usage sketches:
- Add: `python -m src.cli add expense groceries 35.20 apples`
- Balance: `python -m src.cli balance`

This is a hobby project; not production-ready.
