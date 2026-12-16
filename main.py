"""Write the final one-line snooze excuse for the make.fun entry.

The program is intentionally small and deterministic: it validates the
chosen excuse, creates the output directory when needed, and writes the
line with a single trailing newline to /output/entry.txt.
"""

from pathlib import Path


OUTPUT_PATH = Path("/output/entry.txt")
EXCUSE = (
    "I hit snooze because my alarm woke the me who makes promises, "
    "not the me who keeps them."
)
MIN_LENGTH = 1
MAX_LENGTH = 120


def validate_excuse(text: str) -> str:
    """Return text unchanged when it satisfies the entry rules.

    A valid entry is a single non-empty line containing at most 120
    characters. Surrounding whitespace is rejected so the file content
    stays exactly equal to the approved wording.
    """
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(f"excuse must be 1-120 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be exactly one line")
    if text != text.strip():
        raise ValueError("excuse must not have surrounding whitespace")
    return text


def write_entry(path: Path = OUTPUT_PATH, text: str = EXCUSE) -> Path:
    """Validate and write the excuse, creating parent folders if needed."""
    line = validate_excuse(text)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")
    return path


def main() -> None:
    """Run the entry writer."""
    write_entry()


if __name__ == "__main__":
    main()
