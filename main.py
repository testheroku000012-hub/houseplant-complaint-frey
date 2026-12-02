"""The Houseplant's Complaint, One Line.

Writes the single text message a houseplant sends its owner after a
week without water, to /output/entry.txt (MAKEFUN_OUTPUT_DIR).

Deterministic: no network, no randomness, no clock. One line,
15 words, well inside the 1-140 character gate.
"""

import os

LINE = "My leaves are brown, my soil is dust, and you just brought home a replacement."


def main():
    # Self-check the sealed gate before writing: 1-140 chars, one line,
    # at most 20 words, not only whitespace.
    text = LINE.strip()
    assert 1 <= len(LINE) <= 140, "line outside 1-140 char gate"
    assert "\n" not in text, "entry must be a single line"
    assert len(text.split()) <= 20, "entry over 20 words"
    assert text, "entry is only whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
