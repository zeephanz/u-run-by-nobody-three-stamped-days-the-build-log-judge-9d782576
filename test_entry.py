"""Checks for the day 1 stamped build log entry.

These assertions pin the gate (1 to 1000 characters), the ENGINE
stamp, the company name, and the 90 of 100 part score, so a later
day's text cannot be swapped in without updating the checks too.
"""

import importlib.util
import pathlib
import tempfile

spec = importlib.util.spec_from_file_location(
    "main", pathlib.Path(__file__).with_name("main.py")
)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

assert 1 <= len(mod.TEXT) <= 1000, len(mod.TEXT)
assert len(mod.TEXT) == 828, len(mod.TEXT)
assert "Day 1, ENGINE." in mod.TEXT
assert "Proof Before Refund" in mod.TEXT
assert "90 of 100" in mod.TEXT
assert mod.check_text(mod.TEXT) == mod.TEXT

with tempfile.TemporaryDirectory() as folder:
    target = str(pathlib.Path(folder) / "entry.txt")
    assert mod.write_entry(mod.TEXT, target) == 828
    assert pathlib.Path(target).read_text(encoding="utf-8") == mod.TEXT

for bad in ("", "   ", "x" * 1001, "no stamp here"):
    try:
        mod.check_text(bad)
    except (TypeError, ValueError):
        pass
    else:
        raise AssertionError("check_text accepted %r" % bad[:20])

print("ok", len(mod.TEXT))
