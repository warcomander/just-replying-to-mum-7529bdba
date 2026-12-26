"""Just Replying to Mum.

One sentence, 127 characters, about the smallest respectable lie of
the morning. At 6:07 the excuse is kindness: he is only answering his
mother before getting up, a thirty-second errand. By 6:29 the clock
has exposed him. He is still in bed, and the twenty-two minutes have
bought him detailed knowledge of three strangers' wedding photos --
the dresses, the cake, the cousin nobody can name -- while the one
question his mother actually asked, about Sunday lunch, is still
unanswered. That gap is the whole entry: the lie sounds like love,
the evidence is a man scrolling in the dark, and the tail lands on
the lunch he knows nothing about.

Running this file checks the sentence against the competition shape
(one line, 1-240 characters, exactly one full stop at the end, no
wrapping quotes, no stray whitespace) and writes it, plus a single
newline, to /output/entry.txt in UTF-8.
"""

import os
import sys

SENTENCE = (
    "Just replying to Mum, I tell myself at 6:07, and by 6:29 I know "
    "three strangers' wedding photos and nothing about Sunday lunch."
)

DESTINATION = "/output/entry.txt"
MAX_CHARS = 240


def check_shape(text):
    """Return text unchanged, or raise ValueError naming the flaw."""
    problems = []
    if not text:
        problems.append("empty")
    if len(text) > MAX_CHARS:
        problems.append(f"{len(text)} chars over the {MAX_CHARS} cap")
    if text != text.strip():
        problems.append("edge whitespace")
    if any(ch in text for ch in "\n\r\t"):
        problems.append("not a single line")
    if "  " in text:
        problems.append("double space")
    if any(ord(ch) < 32 for ch in text):
        problems.append("control character")
    if text.count(".") != 1 or not text.endswith("."):
        problems.append("not exactly one sentence ending in a full stop")
    if "!" in text or "?" in text:
        problems.append("extra sentence terminator")
    if len(text) >= 2 and text[0] == text[-1] and text[0] in "\"'":
        problems.append("wrapped in quotes")
    if problems:
        raise ValueError("entry shape: " + "; ".join(problems))
    return text


def main():
    line = check_shape(SENTENCE)
    folder = os.path.dirname(DESTINATION)
    os.makedirs(folder, exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8", newline="\n") as out:
        out.write(line)
        out.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
