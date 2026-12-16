#!/usr/bin/env python3
"""Write one funny, realistic 2030 prediction to /output/entry.txt."""

import os

LINE = (
    "In 2030, robot baristas will nail your coffee order, drone couriers "
    "will find your door, and meetings will still start with 'can everyone hear me?'"
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "prediction must be one line"
    assert LINE == LINE.strip() and LINE.isprintable(), "prediction must be clean text"
    assert 1 <= len(LINE) <= 160, f"prediction must be 1-160 chars, got {len(LINE)}"
    LINE.encode("utf-8")  # gate is UTF-8; fail here rather than at write time
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
