"""One reply that stops a heated group chat in its tracks.

The trick is not winning the argument, it is pricing the next
message. Nobody wants to perform the whole thread, voices and
all, in front of the family at Christmas dinner, so the chat
goes quiet on its own. Mum being in the audience raises the
stakes from embarrassing to legendary.
"""

import os
from pathlib import Path

REPLY = (
    "Next person to type reads this entire thread aloud at "
    "Christmas dinner, in everyone's voices. Mum included."
)


def output_path() -> Path:
    """Where the entry lands: $MAKEFUN_OUTPUT_DIR, else /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def check_reply(line: str) -> None:
    """Keep the reply inside the brief and the character gate."""
    if not 1 <= len(line) <= 280:
        raise ValueError(f"reply is {len(line)} characters, gate is 1-280")
    if len(line.split()) > 25:
        raise ValueError("reply must stay within 25 words")
    if line.strip() != line or "\n" in line:
        raise ValueError("reply must be one trimmed line")


def main() -> None:
    check_reply(REPLY)
    target = output_path()
    # Create the output directory only when it is missing; never
    # remove it, and write entry.txt directly at its final path
    # so no temp or dot file ever appears beside it.
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(REPLY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
