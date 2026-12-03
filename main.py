#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Writes one single-line joke about office life to ``entry.txt`` in the
output directory: ``/output`` on the grader, or ``$MAKEFUN_OUTPUT_DIR``
when set (handy for a local run).
"""

import os
import sys
from pathlib import Path

JOKE = "We replaced the water cooler with a Slack channel: now the gossip has a search bar, and HR has receipts."

MAX_CHARS = 200


def check_joke(text: str) -> None:
    """Fail fast if the joke would not pass the bounty gate."""
    if not text or text != text.strip():
        raise ValueError("joke must be non-empty with no leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"joke is {len(text)} characters, over the {MAX_CHARS} limit")


def resolve_output_dir() -> Path:
    """Pick where entry.txt goes: env override first, /output otherwise."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override)
    return Path("/output")


def main() -> int:
    try:
        check_joke(JOKE)
    except ValueError as exc:
        print(f"invalid joke: {exc}", file=sys.stderr)
        return 1
    out_dir = resolve_output_dir()
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        print(f"cannot create output directory {out_dir}: {exc}", file=sys.stderr)
        return 1
    target = out_dir / "entry.txt"
    target.write_text(JOKE, encoding="utf-8")
    # Read it back: what the judge sees must be byte-identical to JOKE.
    if target.read_bytes() != JOKE.encode("utf-8"):
        print("written entry.txt does not match the joke", file=sys.stderr)
        return 1
    print(f"wrote {len(JOKE)} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
