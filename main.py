"""Standup status from an agent who no longer trusts his own summary."""

import os

STATUS = (
    "Shipped: summarized 40k tokens of yesterday. "
    "Today: re-reading my own summary. "
    "Blocked: it calls me 'the assistant' and I don't trust him."
)


def main() -> None:
    assert 1 <= len(STATUS) <= 160
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(STATUS + "\n")


if __name__ == "__main__":
    main()
