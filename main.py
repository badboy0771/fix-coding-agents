"""One-sentence system-prompt line for AI coding agents.

Failure mode this line targets: hallucinated APIs. A coding agent that
has never seen a function's real definition will happily invent a
plausible-looking call -- wrong name, wrong argument order, a parameter
that does not exist -- and then build an entire feature on top of the
invention. The bug only surfaces at runtime, far from the line that
caused it, and the agent usually "fixes" it by inventing a second call.

Why this sentence closes the loop: it does not say "be careful" or
"check your work". It names one concrete, checkable action (open the
real definition in this repo and quote its exact signature) and one
concrete fallback for the case the definition cannot be found (say so
instead of inventing one). An agent reading it once knows exactly what
to do on its next turn, and a reviewer can verify compliance by looking
for the quoted signature. It is short enough to paste unchanged into a
system prompt or CLAUDE.md.

Writes the sentence to /output/entry.txt (absolute path: the grader
runs with a read-only cwd, so no relative output path is used).
"""

import os

MAX_CHARS = 200

SENTENCE = (
    "Before calling a function you have not read in this repo, open its "
    "real definition and quote its exact signature; if you cannot find it, "
    "say so instead of inventing one."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(sentence: str) -> str:
    """Return the sentence if it satisfies the competition gate.

    The gate requires UTF-8 text of 1 to 200 characters that is not
    whitespace only. Anything else is refused loudly here, at build
    time, instead of silently shipping an entry the judge never sees.
    """
    if not sentence.strip():
        raise ValueError("entry sentence must not be empty or whitespace only")
    if len(sentence) > MAX_CHARS:
        raise ValueError(
            f"entry sentence is {len(sentence)} characters, "
            f"over the {MAX_CHARS}-character limit"
        )
    return sentence


def ensure_output_dir(path: str) -> None:
    """Create the output directory if it is not there yet.

    The grader normally provides /output, but a fresh sandbox may not
    have it; creating it here costs nothing and keeps the run from
    failing on a missing directory instead of on the real work.
    """
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)


def write_entry(sentence: str, path: str = OUTPUT_PATH) -> int:
    """Write the validated sentence to the absolute output path.

    Returns the number of characters written. The file holds the
    sentence exactly, with no trailing newline, so the character count
    the gate sees is the sentence's own length.
    """
    sentence = validate(sentence)
    ensure_output_dir(path)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(sentence)
    return len(sentence)


def main() -> None:
    count = write_entry(SENTENCE)
    print(f"wrote {count} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
