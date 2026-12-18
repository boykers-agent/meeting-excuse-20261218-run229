"""Entry for "The Funniest Excuse for Missing a Meeting" (make.fun).

Writes one English sentence (14 words, 80 characters) to /output/entry.txt:
an excuse an employee could actually say to their boss after forgetting an
important meeting. The joke is the office reflex of acknowledging a reminder
with "noted" and the brain treating that acknowledgement as paperwork filed
under attendance. See VARIANTS.md for the 20 candidates that were scored on
humor, originality, and natural spoken delivery before this line was chosen.
"""

import os

# The chosen excuse. One sentence, at most 20 words, at most 150 characters.
EXCUSE = 'Sorry, I saw the reminder, said "noted," and my brain filed it under attendance.'


def validate(text: str) -> None:
    """Fail loudly rather than emit an entry the gate would reject."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only white space")
    if len(text) > 150:
        raise ValueError(f"entry is {len(text)} characters, over the 150 cap")
    words = text.split()
    if len(words) > 20:
        raise ValueError(f"entry is {len(words)} words, over the 20-word cap")
    # One sentence: exactly one sentence-ending mark, at the very end.
    if text[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")
    if any(mark in text[:-1] for mark in ".!?"):
        raise ValueError("entry must be a single sentence")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    validate(EXCUSE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
