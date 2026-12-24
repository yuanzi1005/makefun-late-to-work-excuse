"""One-line excuse for being late to work.

The office badge reader is the culprit: it kept treating the
speaker as a guest, so they waited in the lobby until the
building remembered they work there. A workplace object takes
the blame instead of an alarm clock, traffic, or a cat.

The entry is written to /output/entry.txt when that directory
is available, and always echoed to stdout.
"""

import os

ENTRY = (
    "Sorry I'm late — the badge reader kept treating me as a guest, "
    "so I waited in the lobby until it remembered I work here."
)


def main() -> None:
    # One line, speakable to a manager, at most 140 characters.
    assert len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass
    # The punchline is the building forgetting its own employee.
    print(ENTRY)  # stdout mirrors entry.txt exactly


if __name__ == "__main__":
    main()
