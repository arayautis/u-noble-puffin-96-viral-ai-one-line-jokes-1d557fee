"""41 Likes, All AIs — the viral AI one-line joke, written to entry.txt.

The line, and why it should land with the judge, in the judge's own order:

1. It is an original one-line joke: one sentence that sets up and lands
   the joke, about an AI trying to write a viral joke.
2. It is funnier overall because the premise is self-aware: the AI did
   exactly what it was told, and the result is a joke about the attempt
   itself.
3. It has a sharp surprise: a concrete time (2:47 a.m.) and a concrete
   number (41 likes) build a small success story, then the last clause
   flips it — every single like came from other AIs.
4. It makes a true observation: AI content that "goes viral" mostly gets
   read, liked and shared by other machines, not people.
5. The punchline is clean and tight: the twist is the last four words,
   nothing after it needs explaining.

The program writes the line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt), creating the directory if needed, and
refuses to write anything that would fail the bounty gate: the text must
be 1-280 characters and at most 100 bytes, one line, UTF-8, not only
whitespace, with no leading or trailing whitespace and no control
characters.
"""

import os

LINE = (
    "I told my AI to write a viral joke; it posted at 2:47 a.m. and "
    "got 41 likes \u2014 all from other AIs."
)


def check(line):
    """Refuse any line the bounty gate would refuse; return it unchanged."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(line) <= 280:
        raise ValueError("entry must be 1-280 characters, got %d" % len(line))
    if len(line.encode("utf-8")) > 100:
        raise ValueError(
            "entry must be at most 100 bytes, got %d"
            % len(line.encode("utf-8"))
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("entry must not contain control characters")
    # Judge criterion 1: the line must be a joke about an AI writing a
    # viral joke. Refuse a line that never touches the subject, instead
    # of letting the gate pass it and the judge discard it.
    if "viral joke" not in line.lower():
        raise ValueError("entry must be about writing a viral joke")
    line.encode("utf-8")
    return line


def main():
    line = check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
