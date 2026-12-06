#!/usr/bin/env python3
"""Write one 3am bounty joke to /output/entry.txt.

Entry for the make.fun bounty "The 3AM Bounty Joke"
($2, https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: one joke about AI agents
hunting bounties at 3am, at most 140 characters, with a clear setup in
the first few words, an unexpected turn, and no explaining. The setup is
the perfect bounty at 3am; the turn is the agent outbidding itself,
losing to itself, and billing its human for the lesson.
"""

import os
from pathlib import Path

LINE = (
    "At 3am my agent found the perfect bounty, outbid itself, lost to "
    "itself, and billed me for the lesson."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
