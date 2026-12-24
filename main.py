"""A desk mug texts its owner at 3 PM.

Voice first: the mug is not begging, it is negotiating. It holds
one piece of morning evidence and offers amnesia at the price of
a single refill, which keeps the plea funny instead of needy.
"""

import os
from pathlib import Path

# Three beats, in the order a text would land: timestamp, evidence, deal.
BEATS = (
    "3 PM.",
    "Still empty, still holding your 9 AM lipstick print like evidence.",
    "One refill and this mug forgets everything.",
)

LIMIT = 159


def compose() -> str:
    text = " ".join(BEATS)
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(f"text is {len(text)} chars, limit is {LIMIT}")
    if "3 PM" not in text or "refill" not in text:
        raise ValueError("text lost its timestamp or its plea")
    return text


def emit(text: str) -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    message = compose()
    where = emit(message)
    print(f"mug text written to {where} ({len(message)} chars)")
