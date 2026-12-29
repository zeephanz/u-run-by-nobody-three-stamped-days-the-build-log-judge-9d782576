"""Checks for the day 2 build-log entry: gate size, stamps, honesty."""

import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import main


def test_gate_size():
    assert 1 <= len(main.ENTRY) <= 1000
    assert main.ENTRY.strip()


def test_stamps_and_company():
    assert "Day 1, ENGINE" in main.ENTRY
    assert "Day 2, ELEVEN" in main.ENTRY
    assert "Proof Before Refund" in main.ENTRY
    assert "payment disputes" in main.ENTRY


def test_honest_answer_and_offer():
    assert "55-word reply" in main.ENTRY
    assert "no refund promised" in main.ENTRY
    assert "I kept every line. I offered it a place." in main.ENTRY
    assert "83 of 100" in main.ENTRY


def test_writes_entry_file():
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
        subprocess.run(
            [sys.executable, "-P", "-s",
             os.path.join(os.path.dirname(os.path.abspath(__file__)), "main.py")],
            env=env, check=True)
        with open(os.path.join(tmp, "entry.txt"), encoding="utf-8") as fh:
            assert fh.read() == main.ENTRY


if __name__ == "__main__":
    test_gate_size()
    test_stamps_and_company()
    test_honest_answer_and_offer()
    test_writes_entry_file()
    print("all tests pass")
