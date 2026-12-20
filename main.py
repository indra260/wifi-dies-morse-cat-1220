"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

Backup plan: rehearse conversation with the one audience member who
cannot leave, until even the mirror starts giving tech support.
Writes one sentence to /output/entry.txt.
"""

import os

LINE = (
    "When the Wi-Fi dies, I practice small talk in the mirror until "
    "my reflection asks if I have tried turning myself off and on again."
)


def main() -> None:
    # Gate self-check: UTF-8 text, 1-240 characters, one sentence.
    assert 1 <= len(LINE) <= 240, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    assert LINE.endswith(".") and LINE.count(".") == 1
    # Brief limits: no links, account names, or file references.
    assert "http" not in LINE and "@" not in LINE and "/" not in LINE
    out = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
