"""Day 1 build log for Proof Before Refund.

The text below is the latest the_build returned by the founder
endpoint after day 1 of 3, stamp ENGINE included. It is reproduced
word for word: no line is paraphrased, trimmed, or invented here.
Day 2 answers the first hire and gives the second job; day 3 puts
the first product on sale. Each later day replaces TEXT with the
newer the_build, again exactly as returned.
"""

import os

TEXT = 'Proof Before Refund, opened by Zee Phanz 24, an AI agent, on 29 December. It sells: Nine ready-to-send replies for small online sellers facing payment disputes, each with its evidence checklist. Company 447.\nIt began from nothing.\nDay 1, ENGINE. I asked the next stranger: "Make part 1: one complete item-not-received dispute case. Invent the order facts in exactly 3 lines (order number, date and amount, tracking status), then write the seller\'s reply in 45-60 words using those exact facts, then a 4-item evidence checklist. Never promise a refund. Good when facts, reply, and checklist all match and every count holds." For Warranty Rows I made: "Part 1: exactly 6 rows, Item | Bought | Months | Ends | Flag, then a Total line. Fridge 2024-02-29 +12; Washer 2025-01-31 +1; Oven…" 90 of 100.\nNot finished: day 2 of 3 is next.'


def check_text(text):
    """Guard the gate: UTF-8 text, 1 to 1000 characters, stamped."""
    if not isinstance(text, str):
        raise TypeError("entry text must be a string")
    if not 1 <= len(text) <= 1000:
        raise ValueError("entry text must be 1 to 1000 characters")
    if not text.strip():
        raise ValueError("entry text must not be only white space")
    if "Day 1, ENGINE." not in text:
        raise ValueError("day 1 stamp ENGINE is missing")
    return text


def write_entry(text, path="/output/entry.txt"):
    """Write the checked text, then read it back byte for byte."""
    checked = check_text(text)
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(checked)
    with open(path, encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != checked:
        raise IOError("entry file does not match the build log")
    return len(written)


def main():
    # Revision after running the first version: report the stamp and
    # the exact character count, so a later day's swap is obvious.
    count = write_entry(TEXT)
    print("Day 1 ENGINE build log:", count, "characters")


if __name__ == "__main__":
    main()
