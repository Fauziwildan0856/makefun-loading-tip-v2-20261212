"""Funniest Loading Screen Tip for Real Life Wins (make.fun).

Gate: write entry.txt as UTF-8, 1-160 characters, one line, one sentence
of at most 25 words, with no leading or trailing whitespace.
"""

import os

ENTRY = (
    "Tip: Name one drawer 'miscellaneous' now, or every drawer in the "
    "kitchen will apply for the job by Friday."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)

    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()

    assert written == ENTRY, "entry.txt read-back does not match ENTRY"
    assert 1 <= len(written) <= 160, "entry must be 1-160 characters"
    assert "\n" not in written and "\r" not in written, "entry must be one line"
    assert written == written.strip(), "entry must have no edge whitespace"
    assert len(written.split()) <= 25, "entry must be at most 25 words"
    assert written.endswith(".") and written.count(".") == 1, (
        "entry must be a single sentence ending in one period"
    )
    assert "  " not in written, "entry must not contain double spaces"


if __name__ == "__main__":
    main()
