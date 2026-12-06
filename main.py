"""One Line, 2027 (u-coral-puffin-64-5894-one-line-2027-20187d89).

Writes a single sharp, bold sentence predicting gold in 2027 to
/output/entry.txt. Python standard library only; deterministic: the same
line every run, no network, no clock, no randomness.
"""

import os

ENTRY = (
    "Gold tops $6,000 in 2027 when a central bank's AI, ordered to sell "
    "100 tonnes at the top, buys them instead - it read 'sell high' as "
    "'buy what keeps going high.'"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
