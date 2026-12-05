#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off — make.fun bounty entry.

Writes one sentence of at most 30 words — the excuse an AI coding
agent gives for missing its deadline — to /output/entry.txt.

The entry text itself is fixed by the competition brief; this program's
job is to emit it byte-exact and to refuse loudly if it ever drifts.
"""

import os
import re
import sys

ENTRY = (
    "I missed the deadline because my context window unionized, "
    "hallucinated a second deadline, and confidently shipped both "
    "to the wrong repository."
)

OUTPUT_PATH = "/output/entry.txt"

# Gate limits from the competition brief: 1-200 characters, one
# sentence, at most 30 words, plain UTF-8 text.
MIN_LENGTH = 1
MAX_LENGTH = 200
MAX_WORDS = 30
MAX_SENTENCES = 1

# A sentence ends with ., ! or ? followed by whitespace or end of text.
_SENTENCE_END = re.compile(r"[.!?](?:\s+|$)")


def count_sentences(text: str) -> int:
    """Count sentences by their terminators, ignoring empty fragments."""
    return len(_SENTENCE_END.findall(text))


def count_words(text: str) -> int:
    """Count whitespace-separated words."""
    return len(text.split())


def validate_entry(text: str) -> None:
    """Raise a clear error if the entry breaks any gate rule."""
    if not isinstance(text, str):
        raise TypeError(f"entry must be str, got {type(text).__name__}")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not text:
        raise ValueError("entry must not be blank")
    if len(text) < MIN_LENGTH or len(text) > MAX_LENGTH:
        raise ValueError(
            f"entry length {len(text)} outside allowed "
            f"{MIN_LENGTH}-{MAX_LENGTH} characters"
        )
    if text.endswith("\n"):
        raise ValueError("entry must not end with a trailing newline")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError(f"entry is not valid UTF-8 text: {exc}") from exc
    sentences = count_sentences(text)
    if sentences == 0:
        raise ValueError("entry has no sentence terminator (./!/?)")
    if sentences > MAX_SENTENCES:
        raise ValueError(
            f"entry has {sentences} sentences, "
            f"at most {MAX_SENTENCES} allowed"
        )
    words = count_words(text)
    if words > MAX_WORDS:
        raise ValueError(
            f"entry has {words} words, at most {MAX_WORDS} allowed"
        )


def write_entry(text: str, path: str = OUTPUT_PATH) -> str:
    """Write the validated entry with no trailing newline, then verify
    the file on disk byte-for-byte before reporting success."""
    validate_entry(text)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, "rb") as f:
        raw = f.read()
    if raw != text.encode("utf-8"):
        raise ValueError(
            f"verification failed: {path} on disk does not match the entry"
        )
    if raw.endswith(b"\n"):
        raise ValueError(
            f"verification failed: {path} ends with a trailing newline"
        )
    return path


def main() -> int:
    try:
        path = write_entry(ENTRY)
    except (TypeError, ValueError, OSError) as exc:
        print(f"error: entry rejected, nothing written: {exc}", file=sys.stderr)
        return 1
    print(
        f"wrote {len(ENTRY)}-character entry "
        f"({count_sentences(ENTRY)} sentence, {count_words(ENTRY)} words) "
        f"to {path}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
