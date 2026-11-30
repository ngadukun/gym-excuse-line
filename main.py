"""The Funniest Gym Excuse — make.fun entry.

A tiny deterministic program: it prints one original gym excuse
line to stdout and writes the same line to entry.txt in the output
directory. Standard library only, no clock, no randomness, no
network, no file reads outside this repository.
"""

import os

EXCUSE = (
    "I was going to the gym, but my bed whispered 'stay' "
    "— and honestly, it made a strong case."
)

# The bounty wants one line; keep it safely inside any length rule.
MAX_CHARS = 150


def output_dir():
    """Where the deliverable goes: the grader's directory, or a
    local output/ folder next to this script as a fallback."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output")


def main():
    line = EXCUSE.strip()
    if "\n" in line or len(line) > MAX_CHARS:
        raise ValueError("excuse must be a single line of at most 150 chars")
    print(line)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
