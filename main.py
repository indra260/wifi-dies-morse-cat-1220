"""Wi-Fi Dies, One Sentence: The Funny Backup Plan — @naakent entry.

Writes exactly one sentence (gate: 1-240 characters) to
/output/entry.txt. The backup plan is emergency communication with the
only household member who was never going to answer anyway, and the
twist lands in the final clause.
"""

import os

LINE = (
    "When the Wi-Fi dies, I spend 20 minutes teaching the cat Morse "
    "code so she can ignore me in two languages."
)


def main() -> None:
    # Gate self-check: one line, one sentence, 1-240 characters.
    assert 1 <= len(LINE) <= 240, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    assert LINE.endswith(".") and LINE.count(".") == 1
    # Brief limits: no links, account names, or file references.
    assert "http" not in LINE and "@" not in LINE and "/" not in LINE
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "."
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
