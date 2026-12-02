"""The Alarm Clock's Funniest Excuse — entry writer.

Writes the alarm clock's own excuse for letting its owner sleep in to
/output/entry.txt (or $MAKEFUN_OUTPUT). Python 3.13, stdlib only.
Deterministic: same bytes every run.
"""

import os

ENTRY = (
    "I rang at seven. You mumbled \u2018five more minutes\u2019 "
    "\u2014 I took that as a binding contract."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 100, f"entry is {len(ENTRY)} chars, limit is 100"
    out_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
