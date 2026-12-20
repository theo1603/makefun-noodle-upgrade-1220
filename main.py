"""One Packet, One Genius Upgrade entry.

Writes one sentence (at most 180 characters) naming the single best
upgrade for a packet of instant noodles to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).

The upgrade: hot oil poured over garlic, chili and scallion in the
bowl itself, so the aromatics bloom before the noodles are tossed
through -- one cheap, practical technique with a big sensory payoff.

Python 3 standard library only; no network, no randomness, no input
files. Deterministic: every run writes the exact same bytes.
"""

import os

LINE = (
    "Sizzle garlic, chili flakes and scallion under smoking-hot oil "
    "in the bowl, then toss the noodles until every glossy strand "
    "steams with fiery, savory noodle-bar perfume."
)


def main() -> None:
    # The gate only accepts 1-180 UTF-8 characters, not only white
    # space: refuse to write anything that would fail it.
    if not 1 <= len(LINE) <= 180 or not LINE.strip():
        raise ValueError("entry line fails the gate: %r" % LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
