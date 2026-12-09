"""Late Again — the one-line excuse.

The joke turns a late arrival into a small domestic feud between two
versions of the same person. The evening version was responsible and
set three separate alarms, convinced that morning would go smoothly.
The morning version woke up, looked at every one of those alarms, and
dismissed each of them purely out of spite — not because of oversleeping
by accident, but as a deliberate, petty rebellion against last night's
good intentions. Now the speaker stands in front of everyone, late,
and the only honest move left is to apologise on behalf of both selves
at once: the planner who tried and the snoozer who sabotaged the plan.
Nobody else is blamed; the whole excuse is self-inflicted, which is
exactly what makes it funny instead of defensive.
"""

import os

ENTRY = (
    "Yesterday-me set three alarms and today-me snoozed every single "
    "one out of spite, so I'm here to apologize for both of us."
)

# Three alarms, three snoozes, zero excuses left — that is the whole gag.
# The output path is fixed so the result is easy to find and check.
OUTPUT_PATH = "/output/entry.txt"


def main():
    """Write the excuse line to a file, byte for byte, no extra newline."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Open in binary mode and encode as UTF-8 so the file holds exactly
    # the characters of ENTRY and nothing else — no trailing newline.
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(ENTRY.encode("utf-8"))
    # The entry file should be world-readable, like a normal text file.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
