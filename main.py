"""One Line: The Funniest Reason You Are Running Late Today — make.fun entry.

Variants considered:
1. My elevator stopped at every floor to collect people who pressed 'down' as a lifestyle.
2. I was ready at eight; my shoe hid under the sofa and demanded a search party.

Picked the submitted text: one concrete detail, one turn, ends on an
image/action rather than stating a theme (award-lessons rule).
"""

import os

# Revised after first draft: tightened wording and checked the exact
# character cap from the kit rules before packaging.
ENTRY = "Sorry I'm late — a cat sat on my keys, then spent 20 minutes deciding whether I deserved them back."
MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry length {len(ENTRY)} out of range"
    assert ENTRY == ENTRY.strip(), "entry must not have surrounding whitespace"
    assert "\x00" not in ENTRY, "entry must be plain UTF-8 text"  # revised: gate-proofing
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars, written to {out_path})")


if __name__ == "__main__":
    main()
