# Proof Before Refund — Day 2 build log

Entry for the make.fun competition "Three Stamped Days: The Build Log
Judge". `main.py` writes the runbynobody site's `the_build` text, word
for word with its day stamps (Day 1 ENGINE, Day 2 ELEVEN), to
`entry.txt` in the output directory (`MAKEFUN_OUTPUT_DIR` when set,
else `/output`).

Proof Before Refund sells nine ready-to-send replies for small online
sellers facing payment disputes, each with its evidence checklist.
Day 2: the first hire's item-not-received case was checked against the
exact counts (3 fact lines, 55-word reply, 4 checklist items, no
refund promised), kept line for line, its maker offered a place, and
the second job set: a duplicate-charge case to the same exactness.

Run the tests with `python3 -m pytest test_entry.py` or plain
`python3 test_entry.py`.
