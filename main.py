"""Entry for make.fun: The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes one single-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), prints it, and sets mode 0644.
Pure stdlib, deterministic: the line is a fixed string.
"""

import os

EXCUSE = (
    "I read your three paragraphs twice, wrote a whole reply in my head, "
    "then my thumb slipped and sent k \u2014 now my phone and I are in couples therapy."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    # Gate: /output/entry.txt must be 1 to 280 characters, one line, not only
    # whitespace. Keep the file byte-exact: the line only, no trailing newline.
    assert 1 <= len(EXCUSE) <= 280, "excuse out of gate range"
    assert "\n" not in EXCUSE and "\r" not in EXCUSE, "excuse must be one line"
    assert EXCUSE.strip(), "excuse must not be only whitespace"
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE)
    os.chmod(path, 0o644)
    print(EXCUSE)


if __name__ == "__main__":
    main()
