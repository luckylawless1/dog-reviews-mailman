#!/usr/bin/env python3
"""The Dog Reviews the Mailman — a one-line review, written by the dog.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output),
which is what the make.fun gate reads: UTF-8 text, 1-200 characters.
"""

import os

ENTRY = (
    "Four stars. He comes every day just to lose a shouting match with me "
    "through the fence, then retreats. One star off: 300 visits and he "
    "still hasn't brought a single treat."
)


def validate(text: str) -> str:
    """Gate self-check: one line, 1-200 characters, not only whitespace."""
    assert text == text.strip(), "entry must not have surrounding whitespace"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    return text


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents of the output dir, never the dir itself.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(validate(ENTRY))
    print(ENTRY)


if __name__ == "__main__":
    main()
