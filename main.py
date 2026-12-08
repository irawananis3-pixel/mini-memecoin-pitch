#!/usr/bin/env python3
"""One-Line Memecoin Pitch — make.fun mini entry.

Running this program writes exactly one memecoin pitch to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output): UTF-8 text,
one line, no trailing newline.
"""

import os

LINE = (
    "SorryCoin: the first memecoin that rug-pulls you politely, "
    "then mails a handwritten apology and a 10% coupon for your next loss."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
