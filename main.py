"""Just Replying to Mum -- one sentence about the morning lie.

The lie is small and respectable: at 6:07 he is only answering his
mother, a thirty-second kindness before getting up. The clock gives
him away. By 6:29 he is still in bed, and what the twenty-two minutes
bought was not a reply but three strangers' wedding photos, absorbed
in detail, while the one thing his mother actually asked about --
Sunday lunch -- remains completely unknown. The sentence holds the
excuse, the two timestamps that betray it, and the useless knowledge
it purchased, in one breath and in the plain voice of a man who has
done this every morning this week.

The program validates that the entry obeys the competition shape --
a single line of 1 to 240 characters, no wrapping quotes, no edge
whitespace, exactly one sentence ending in a full stop -- and then
writes it, followed by one newline, to /output/entry.txt as UTF-8.
"""

import os
import sys

ENTRY = (
    "Just replying to Mum, I tell myself at 6:07, and by 6:29 I know "
    "three strangers' wedding photos and nothing about Sunday lunch."
)

OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text):
    """Raise ValueError unless text is one clean, single sentence."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= 240:
        raise ValueError(f"entry length {len(text)} outside 1-240 characters")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be a single line without tabs")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if any(ord(char) < 32 for char in text):
        raise ValueError("entry must not contain control characters")
    if text[0] in "\"'" and text[-1] == text[0]:
        raise ValueError("entry must not be wrapped in quotes")
    if not text.endswith("."):
        raise ValueError("entry must end with a full stop")
    terminators = sum(text.count(mark) for mark in ".!?")
    if terminators != 1:
        raise ValueError("entry must be exactly one sentence")
    return text


def main():
    sentence = validate_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(sentence + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
