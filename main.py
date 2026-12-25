"""Entry for make.fun bounty: The Resolution I Already Broke.

Writes one funny line naming a broken New Year's resolution and how it
broke, to /output/entry.txt (UTF-8, single line, 1-160 characters).
The punchline lands in the final words: "book 44".
"""

import os

LINE = (
    "My resolution was to read the 43 books on my shelf before buying more, "
    "so on Jan 2 I bought a bigger shelf — and book 44."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"entry length {len(LINE)} outside 1-160"
    assert LINE.strip(), "entry must contain non-whitespace characters"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
