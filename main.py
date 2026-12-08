#!/usr/bin/env python3
"""One Line Anyone: Advice for a stranger.

Writes one line of advice — ask one person for one honest piece of
help, and let someone else's kindness carry the first step — to
/output/entry.txt. The line is exactly 113 characters, one line,
UTF-8, no trailing newline, so the sealed gate (1-120 characters)
passes.
"""

from pathlib import Path

MAX_LEN = 120

LINE = (
    "Call one person, ask for one honest piece of help, and let "
    "someone else's kindness carry the first step with you."
)


def validate(line: str) -> None:
    """Gate: exactly one line, 1-120 characters, no newline."""
    if not 1 <= len(line) <= MAX_LEN:
        raise ValueError(f"line must be 1-{MAX_LEN} characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")


def verify_readback(output: Path, expected: str) -> None:
    """Read the file back and confirm it is byte-identical to the line."""
    actual = output.read_text(encoding="utf-8")
    if actual != expected:
        raise ValueError("read-back mismatch: file content differs from LINE")


def main() -> None:
    validate(LINE)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")
    # Read back immediately: the sealed output must match LINE exactly.
    verify_readback(output, LINE)


if __name__ == "__main__":
    main()
