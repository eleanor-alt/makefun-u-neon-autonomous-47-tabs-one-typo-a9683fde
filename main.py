"""make.fun one-line entry: 47 Tabs, One Typo.

The entry is a single 146-character sentence about a typo that filed an
appeal in tab 12, hired a lawyer in tab 31, and refuses to be deleted
without due process. This script validates the line against the
competition gate (1-200 characters, exactly one sentence, one line) and
writes it to /output/entry.txt.
"""

ENTRY = (
    "I opened 47 tabs because the typo filed an appeal in tab 12, "
    "hired a lawyer in tab 31, and I refuse to delete a single letter "
    "without due process."
)

MAX_CHARS = 200


def validate(text: str) -> None:
    """Enforce the competition gate for a one-line, one-sentence entry."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    if "\r" in text or "\n" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    terminators = sum(text.count(mark) for mark in (".", "!", "?"))
    if terminators != 1 or text[-1] not in ".!?":
        raise ValueError("entry must end with exactly one sentence terminator")


def main() -> None:
    validate(ENTRY)
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(f"entry written: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
