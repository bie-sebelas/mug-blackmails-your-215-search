"""Mug Blackmails Your 2:15 Search.

An empty coffee cup texts its owner at 3:00 PM. The program keeps the
threat inside the 160-byte cap and makes sure both timestamps stay:
the innocent one in the greeting and the incriminating one at the end.
"""

import os
from pathlib import Path

TEXT = (
    "Hey Sam, it is 3:00 PM and I have been staring at 0 drops since "
    "noon; refill me now before I start sharing what you really "
    "googled during your 2:15 meeting."
)
LIMIT = 160


def vet_text(message: str) -> None:
    assert 120 <= len(message.encode("utf-8")) <= LIMIT, len(message)
    # Two clocks, one grudge: 3:00 PM complains, 2:15 accuses.
    assert message.index("3:00 PM") < message.index("0 drops")
    assert message.index("noon") < message.index("2:15 meeting")
    assert message.startswith("Hey Sam,")
    assert message.endswith("2:15 meeting.")
    # The mug speaks in first person; keep its voice intact.
    assert "refill me now" in message and "sharing what you really" in message
    assert message.count(";") == 1, "single turn from plea to blackmail"
    # A text message is one printable line with no wasted spacing.
    assert all(ord(ch) >= 32 for ch in message), "control character in text"
    assert "  " not in message and message == message.strip()


def main() -> None:
    vet_text(TEXT)
    inbox = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    inbox.mkdir(parents=True, exist_ok=True)
    delivered = inbox / "entry.txt"
    delivered.write_text(TEXT + "\n", encoding="utf-8")
    # What Sam reads must be exactly what the mug sent.
    assert delivered.read_text(encoding="utf-8").rstrip("\n") == TEXT


if __name__ == "__main__":
    main()
