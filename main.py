#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes one original office-life joke, exactly one sentence, to
/output/entry.txt. Deterministic, offline, standard library only.
"""

import os
from pathlib import Path

# One original one-liner: the watercooler -> Slack swap, with the
# punchline that searchable gossip hands HR a performance-review quote.
# Present tense keeps the payoff immediate: HR quotes it back, now.
JOKE = (
    "We replaced the watercooler with Slack, so now the gossip is "
    "searchable and HR quotes it back to you in your performance review."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file holds exactly the joke, nothing else.
    (out_dir / "entry.txt").write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
