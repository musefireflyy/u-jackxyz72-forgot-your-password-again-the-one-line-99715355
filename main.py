"""Forgot Password: a one-line excuse for the login screen.

The program writes a single line of at most 140 characters to
entry.txt in the output directory: the excuse given after forgetting
a password again, carrying one believable personal detail.
"""

import os

# The older note is the personal detail: this has happened before,
# and past-me already tried to warn present-me about it.
# Finisher re-check (27 Dec): output stays one line under the gate.
EXCUSE = (
    "Again? I wrote it on the sticky note under my keyboard, "
    "right over my older note that says: stop writing passwords there."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
