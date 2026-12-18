"""Entry for "The Funniest Excuse for Missing a Meeting" (make.fun).

Writes one English sentence (14 words, 80 characters) to /output/entry.txt:
an excuse an employee could actually say to their boss after forgetting an
important meeting. The joke is the office reflex of acknowledging a reminder
with "noted" and the brain treating that acknowledgement as paperwork filed
under attendance. See VARIANTS.md for the 20 candidates that were scored on
humor, originality, and natural spoken delivery before this line was chosen.

Why this line won the variant scoring:

- Sayable: it opens with a plain apology and uses only everyday office
  words, so it reads like something a person would actually say out loud to
  a boss, not a written one-liner.
- Specific mechanism: the failure is named precisely -- seeing the
  reminder, answering "noted", and the brain filing that acknowledgement
  away as if attendance were handled. The excuse admits the real mistake
  (treating a reminder as the meeting itself) instead of inventing an
  external cause, which keeps it honest and therefore funnier.
- Single beat: setup ("saw the reminder"), reflex ("said noted"), and
  punchline ("filed it under attendance") land in one breath with no
  subordinate clause slowing the delivery.
- Compact: 14 words / 80 characters leaves headroom under both gate caps
  (20 words, 150 characters), so no trimming is needed and the rhythm of
  the spoken line stays intact.

Gate constraints enforced below before anything is written:

- exactly one sentence, ending in sentence punctuation;
- at most 20 words;
- at most 150 characters;
- non-empty, no leading/trailing white space, no line breaks, UTF-8.
"""

import os

# Gate caps from the bounty spec. Kept as named constants so the limits are
# auditable in one place and the validator messages can quote them.
MAX_WORDS = 20
MAX_CHARS = 150

# The chosen excuse. One sentence, at most 20 words, at most 150 characters.
# Do not reword: this exact line is the scored entry (see VARIANTS.md).
EXCUSE = 'Sorry, I saw the reminder, said "noted," and my brain filed it under attendance.'


def validate(text: str) -> None:
    """Fail loudly rather than emit an entry the gate would reject.

    Checks, in order: non-empty, no surrounding white space or line breaks,
    character cap, word cap, exactly one sentence, UTF-8 encodable. Every
    failure raises ValueError with the measured value so a rejected edit is
    diagnosable from the message alone.
    """
    if not isinstance(text, str):
        raise ValueError(f"entry must be a string, got {type(text).__name__}")
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only white space")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing white space")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be a single line without tabs")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} cap"
        )
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(
            f"entry is {len(words)} words, over the {MAX_WORDS}-word cap"
        )
    # One sentence: exactly one sentence-ending mark, at the very end.
    # Interior marks (e.g. an abbreviation or a second clause ending in a
    # period) would make the gate read it as more than one sentence.
    if text[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")
    interior_marks = [mark for mark in text[:-1] if mark in ".!?"]
    if interior_marks:
        raise ValueError(
            "entry must be a single sentence; found interior "
            f"sentence punctuation: {''.join(interior_marks)!r}"
        )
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
