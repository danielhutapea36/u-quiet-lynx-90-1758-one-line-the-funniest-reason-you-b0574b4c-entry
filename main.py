#!/usr/bin/env python3
"""One Line: The Funniest Reason You Are Running Late Today.

make.fun bounty u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c.
Prints exactly one line: the funniest excuse for running late today.
Deterministic: same output on every run, no input, no network, no randomness.
"""

LINE = (
    "My umbrella flipped inside out, caught the wind like a sail, "
    "and dragged me three blocks in the wrong direction."
)

# Brief gates: the line must stand alone and land on first read, with no
# setup and no explaining afterwards. Enforce that shape at runtime so a
# bad edit can never ship a multi-line or empty entry.
MAX_CHARS = 200


def validate(line: str) -> str:
    text = line.strip()
    if not text:
        raise ValueError("entry line must not be empty")
    if "\n" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    if not text.endswith("."):
        raise ValueError("entry line must end with a full stop")
    return text


def main() -> None:
    print(validate(LINE))


if __name__ == "__main__":
    main()
