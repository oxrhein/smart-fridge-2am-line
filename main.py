"""Smart fridge 2 AM group-chat line entry for make.fun.

Writes exactly one short sentence (at most 180 characters) to
entry.txt inside the output directory named by MAKEFUN_OUTPUT_DIR
(default /output): the message a smart fridge sends to the family
group chat after the fourth door opening at 2 AM.
"""

import os

LINE = (
    "Family group update: he opened me four times at 2 a.m., ate the "
    "cheese standing up, and whispered 'just checking' \u2014 to a fridge."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    with open(entry_path, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == LINE, "entry.txt does not match the fridge line"
    assert 1 <= len(written) <= 180, "line must be 1-180 characters"
    print(LINE)


if __name__ == "__main__":
    main()
