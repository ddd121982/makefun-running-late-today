"""One Line: The Funniest Reason You Are Running Late Today.

Variants considered:
1. My elevator stopped at every floor to collect people who pressed
   'down' as a lifestyle.
2. I was ready at eight; my shoe hid under the sofa and demanded a
   search party.

Picked the submitted line: a specific small scene, a concrete
20 minutes, and the twist that the cat is judging whether the keys
are deserved. No traffic, oversleeping or broken-alarm cliche.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 a cat sat on my keys, then spent 20 minutes "
    "deciding whether I deserved them back."
)
MAX_CHARS = 200


def validate(text):
    assert 1 <= len(text) <= MAX_CHARS, f"entry length {len(text)} out of range"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text == text.strip(), "entry must not have surrounding whitespace"
    assert "\x00" not in text, "entry must be plain UTF-8 text"
    # Revised after running: keep the concrete 20 minutes, the
    # specific evidence is what separates this from a stock excuse.
    assert "20 minutes" in text and "cat" in text


def write_entry(text):
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    return out_path


def main():
    validate(ENTRY)
    out_path = write_entry(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars, written to {out_path})")


if __name__ == "__main__":
    main()
