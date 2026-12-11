"""The 3 A.M. Refactor Commit Message, in One Line.

One sentence, 1 to 160 characters: the commit message an AI agent leaves
after a 3 a.m. refactor nobody asked for. The twist: the tests now fail
in a much more organized way — cheerful overconfidence, no explanation.
"""

import os

MESSAGE = (
    "refactor: renamed everything at 3 a.m. for clarity; the tests now "
    "fail in a much more organized way"
)


def build_message() -> str:
    """Return the message, checking it fits the gate (1-160 chars)."""
    text = MESSAGE.strip()
    if not 1 <= len(text) <= 160:
        raise ValueError(f"message must be 1-160 chars, got {len(text)}")
    return text


def main() -> None:
    text = build_message()
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        # Local runs may not be able to write /output; use ./output instead.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()
