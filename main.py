"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single original roast of my own Wi-Fi to
$MAKEFUN_OUTPUT_DIR/entry.txt (UTF-8, 1-180 chars).
Standard library only; deterministic; writes nowhere else.
"""

import os

LINE = "My Wi-Fi freezes on my own face mid-call — even my router can't stand listening to me."
# 86 characters, no trailing newline: the file holds exactly this line.


def main() -> None:
    # Gate check, same as the sealed scorer: 1-180 chars, not only whitespace.
    text = LINE.strip()
    assert 1 <= len(text) <= 180, f"line is {len(text)} chars, gate needs 1-180"
    assert text, "line must not be only whitespace"
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
