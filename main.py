#!/usr/bin/env python3
"""Your Alarm Clock Went on Strike: One-Sentence Excuse.

Deterministic entry: writes the alarm clock's own one-sentence excuse
to entry.txt. No network, no randomness, no external dependencies.
"""

import os
import stat

# The excuse, in the clock's own resentful voice: replaced by six
# phone alarms and a sunrise lamp, kept on the nightstand only for
# the aesthetic — so this morning it behaved like decor. Revision:
# the specific replacements sharpen the grievance, and ending on
# "the aesthetic overslept" lands the punchline in the final words.
LINE = (
    "You replaced me with six phone alarms and a sunrise lamp but "
    "kept me on the nightstand for the aesthetic, so this morning "
    "the aesthetic overslept."
)


def main() -> None:
    line = LINE.strip()
    assert line, "line must be non-blank"
    assert "\n" not in line and "\r" not in line, "line must be single-line"
    assert len(line) <= 280, f"line is {len(line)} chars, limit is 280"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.umask(0o022)
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
