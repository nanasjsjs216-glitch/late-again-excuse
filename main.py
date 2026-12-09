"""Late Again — The One-Line Excuse.

Writes a single apologetic excuse line to /output/entry.txt.
Standard library only. No network, no randomness, no clock.
The output is deterministic: the same line, every run.
Yesterday-me made the plan; today-me broke it on purpose — and both
of us are sorry, in exactly one sentence.
Note: the three alarms were real; the snoozing was deliberate.
"""

import os
import stat

ENTRY = (
    "Yesterday-me set three alarms and today-me snoozed every single one "
    "out of spite, so I'm here to apologize for both of us."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write the excuse line exactly once, with no trailing newline."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
