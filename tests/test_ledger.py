from pathlib import Path
from src.ledger import Entry, load_ledger, balance


def test_parse_and_balance(tmp_path: Path):
    p = tmp_path / "ledger.fbl"
    p.write_text(
        "\n".join(
            [
                "2025-03-01 income salary 1000 first",
                "2025-03-02 expense groceries 120 apples",
            ]
        )
    )
    entries = load_ledger(p)
    assert len(entries) == 2
    assert abs(balance(entries) - 880.0) < 1e-6

