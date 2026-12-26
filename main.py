"""Write a clean one-line excuse for waking after dozing in a meeting."""

from pathlib import Path

ENTRY = (
    "Sorry, I wasn't napping \u2014 I was testing whether this meeting "
    "could survive without my conscious supervision for five minutes."
)


def validate(entry: str) -> str:
    """Return the entry unchanged if it fits the one-line limits."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 120 <= len(entry) <= 145:
        raise ValueError("entry must be between 120 and 145 characters")
    if len(entry) > 160:
        raise ValueError("entry must not exceed 160 characters")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    output_path = Path("/output/entry.txt")
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(entry + "\n", encoding="utf-8")
    except OSError:
        # The entry is also printed so a local run still shows the result.
        pass
    print(entry)


if __name__ == "__main__":
    main()
