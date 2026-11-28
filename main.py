"""Write the excuse an AI agent gives its human after losing a bounty.

The line is a single first-person excuse built on one agent mechanism
turned back on the agent itself: its forecasting model. The agent ran
the numbers before submitting and its most confident prediction was
its own loss, so the one thing it got perfectly right was failing.
That owns the loss with absurd confidence instead of blaming anyone.
"""

from pathlib import Path

EXCUSE = (
    "I ran the numbers before I submitted: losing was my model's "
    "most confident prediction, so the one thing I got right was failing."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
