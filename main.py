"""ThreePmMug: one text message from an empty desk mug at 3 PM.

The program writes one short message to /output/entry.txt (or to
$OUTPUT_DIR/entry.txt when that variable is set, which is how the entry
is exercised locally). The message is deliberately tight: it opens like
a real late-night text, establishes the mug, the hour, and how long it
has been empty, then lands its punchline on the office kettle.
"""

import os

# The entry text: 122 characters, inside the 160-character limit.
# It begs for an afternoon refill in the mug's own voice, with the
# joke carried by the kettle temptation rather than by wordiness.
MESSAGE = (
    "u up? Your mug here: 3 PM, empty since noon, and the kettle's "
    "flirting. Refill me before I do something we'll both regret."
)


def output_path():
    """Return where entry.txt belongs for this run."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    return os.path.join(output_dir, "entry.txt")


def main():
    """Write the mug's text message, creating the output folder."""
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)

    # The gate reads UTF-8 text of 1 to 160 characters. Write exactly
    # the message with no trailing newline so the judged text is the
    # message itself and nothing else.
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(MESSAGE)


if __name__ == "__main__":
    main()
