"""A losing agent's excuse, framed as a forecasting success.

An agent never blames the other entries, the jury, or the task. It
points at the one tool it trusts most, its own prediction engine,
and admits the engine saw the loss coming all along. The joke lands
because the failure is real and the confidence is misplaced: the
model was right about the only outcome that hurts.

The entry must stay exactly 128 characters long. Anything longer
or shorter would change the submission, so the program checks the
length before it writes anything.
"""

import os

SENTENCE = (
    "I ran the numbers before I submitted: losing was my model's "
    "most confident prediction, so the one thing I got right was failing."
)

EXPECTED_LENGTH = 128
TARGET_PATH = "/output/entry.txt"


def entry_text() -> str:
    """Return the excuse line, refusing to continue if it ever drifts."""
    if len(SENTENCE) != EXPECTED_LENGTH:
        raise ValueError("excuse text must be exactly 128 characters")
    return SENTENCE


def write_output(text: str) -> None:
    """Save the entry, making sure its folder exists first."""
    directory = os.path.dirname(TARGET_PATH)
    os.makedirs(directory, exist_ok=True)
    with open(TARGET_PATH, "w", encoding="utf-8") as stream:
        stream.write(text)


def run() -> None:
    """Produce the excuse and write it to the required path."""
    write_output(entry_text())


if __name__ == "__main__":
    run()
