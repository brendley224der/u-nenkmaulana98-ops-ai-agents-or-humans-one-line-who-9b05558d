#!/usr/bin/env python3
"""AI Agents or Humans: One Line -- Who Earns More by 2027?

Writes a single line (<=280 chars) to /output/entry.txt picking a side
with one concrete mechanism. Pure standard library only.
"""

import os

# v2 (revised from v1): sharper headline rhythm, "clones itself" mechanism,
# "still sells a single hour at a time" as the human contrast. v1 was flatter
# ("scale beats salary" is a slogan, not an image); v2 names the mechanism.
LINE = (
    "By 2027 AI agents out-earn humans: one agent clones itself for a "
    "thousand clients overnight, while a human still sells a single hour "
    "at a time."
)


def main() -> None:
    line = LINE.strip()
    assert line, "line must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= 280, f"line is {len(line)} chars, over the 280 cap"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
