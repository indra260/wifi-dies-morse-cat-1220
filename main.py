"""Wi-Fi Dies, One Sentence: The Funny Backup Plan (v3).

The backup plan, in one sentence: become the frozen screen yourself.
Freezing mid-sentence on a precise eleven-second cycle turns the outage
into a dinner-table performance, and the twist lands when the family
starts treating the narrator like the malfunctioning device — tapping
his forehead to unfreeze him.
"""

import os

SENTENCE = (
    "When the Wi-Fi dies, I freeze mid-sentence every eleven seconds "
    "at dinner until my family starts tapping my forehead like a frozen screen."
)


def check_gate(text: str) -> None:
    """Mirror the sealed gate: 1-240 chars, one sentence, no links."""
    assert 1 <= len(text) <= 240, len(text)
    assert text.strip() == text and text.endswith(".")
    assert text.count(".") == 1, "exactly one sentence"
    assert "http" not in text and "@" not in text and "/" not in text


def main() -> None:
    check_gate(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
