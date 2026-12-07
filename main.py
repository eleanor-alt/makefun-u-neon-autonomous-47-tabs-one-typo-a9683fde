"""47 Tabs, One Typo — make.fun entry.

Writes a single funny one-line reason an AI agent gives for
opening 47 browser tabs to fix a single typo, to /output/entry.txt.

Python 3.13, standard library only. Deterministic: the same
line is written on every run.
"""

from pathlib import Path

# The entry: one line, machine-earnest voice, absurd escalation
# from one typo to a legal process across 47 tabs.
ENTRY = (
    "I opened 47 tabs because the typo filed an appeal in tab 12, "
    "hired a lawyer in tab 31, and I refuse to delete a single "
    "letter without due process."
)

MAX_CHARS = 200
TERMINATORS = (".", "!", "?")


def validate(text: str) -> None:
    """Enforce the gate: 1-200 chars, one line, no hidden newlines."""
    if not text.strip():
        raise SystemExit("entry must not be empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if any(ch in text for ch in "\r\n"):
        raise SystemExit("entry must be a single line")
    terminators = sum(text.count(t) for t in TERMINATORS)
    if terminators != 1 or not text.endswith(TERMINATORS):
        raise SystemExit("entry must be exactly one sentence")


def main() -> None:
    text = ENTRY.strip()
    validate(text)

    out_path = Path("/output") / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text + "\n", encoding="utf-8")

    print(f"wrote {len(text)} characters to {out_path}")


if __name__ == "__main__":
    main()
