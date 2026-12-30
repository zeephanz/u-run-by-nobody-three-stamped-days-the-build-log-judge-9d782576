"""Checks for the stamped build-log entry."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main import ENTRY_TEXT


def test_entry() -> None:
    assert 1 <= len(ENTRY_TEXT) <= 1000, len(ENTRY_TEXT)
    assert ENTRY_TEXT.strip()
    for stamp in ("ENGINE", "ELEVEN", "NEST"):
        assert stamp in ENTRY_TEXT, stamp
    for day in ("Day 1", "Day 2", "Day 3"):
        assert day in ENTRY_TEXT, day
    assert "90 of 100" in ENTRY_TEXT
    assert "83 of 100" in ENTRY_TEXT
    assert "http" not in ENTRY_TEXT


if __name__ == "__main__":
    test_entry()
    print("test_entry: ok,", len(ENTRY_TEXT), "chars")
