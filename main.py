#!/usr/bin/env python3
"""Sell ice to a penguin, in one line, written to /output/entry.txt.

Entry for make.fun's "Sell Ice to a Penguin in One Line" bounty. The
program holds a small workshop of candidate pitch lines, scores each
against the judge's brief -- one line that pitches ice to a penguin,
funnier on a first read, convincing enough that the sale could happen,
original, and spending its 199 characters well -- and writes the best one
to /output/entry.txt, exactly as the competition's program/v1 harness
expects.

Version 2 is a full rework of the v1 entry (rank 1142/2755 in round 2).
The v1 line sold status through colony gossip and a walrus who bought
two; it read like generic ad copy and its middle sagged. V2 drops the
walrus entirely and finds a fresher, penguin-specific angle: gentoo
penguins propose with a pebble, so this cube is the proposal gift that
beats every pebble on the beach -- romance as the reason to buy, which
no snow, cold or fish joke can touch.
"""

import os

# Candidates: (line, why it scores the way it does, sub-scores in the
# brief's own order: pitches ice to a penguin, funnier, more convincing,
# more original, spends its characters well).
# The brief warns against the moves a hundred other lines will reach for:
# snow, cold and fish jokes. Every candidate below sells a motive instead
# of temperature: romance, ownership, real estate, honesty, a fresh start,
# retirement, or a timeshare.
CANDIDATES = [
    (
        "Every penguin proposes with a pebble \u2014 be the first to "
        "propose with a cube. Hand-carved, one of one, and she'll say "
        "yes before the colony's bachelors have even found their pebbles.",
        "best: a real penguin ritual (the pebble proposal) turned into "
        "the reason to buy, with a surprise turn, a motive that matters "
        "to a penguin, and no snow, cold or fish anywhere; 'the colony's "
        "bachelors' sharpens the race at the end",
        (10, 10, 9, 10, 9),
    ),
    (
        "You're standing on ice you don't own. This cube comes with a "
        "deed, your name carved into it, and bragging rights no penguin "
        "on this berg can borrow, rent, or steal.",
        "ownership is a strong motive and the deed is original, but the "
        "setup lectures the penguin instead of making him laugh",
        (10, 8, 9, 9, 8),
    ),
    (
        "Location, location, location: this cube is on the sunny side of "
        "the berg, pre-furnished with a view, and the neighbours have "
        "already made three offers. Yours, if you're quick.",
        "the estate-agent voice is funny and scarcity sells, but three "
        "offers is a familiar sales trope wearing a penguin suit",
        (10, 9, 8, 9, 8),
    ),
    (
        "I'll be honest \u2014 you don't need this ice. You need what "
        "comes with it: the only cube on the berg the other penguins "
        "point at, whisper about, and quietly wish they'd bought first.",
        "the honest-salesman turn is disarming and funny, but it spends "
        "its best characters on a confession, not on the sale",
        (10, 9, 8, 9, 8),
    ),
    (
        "She took the nest, the pebbles, and the good berg. Start over "
        "with this cube \u2014 hand-carved, yours alone, and the first "
        "thing on this ice that's ever been truly yours.",
        "the divorce setup lands a laugh, but sympathy is a weaker "
        "motive than romance, and the pitch arrives late",
        (10, 9, 7, 9, 8),
    ),
    (
        "Every penguin's retirement is melting. This cube is your nest "
        "egg: hand-carved, portable, and the only savings account that "
        "never makes you waddle to the bank.",
        "the nest-egg metaphor is neat, but 'melting' leans on the cold "
        "the brief warns against, and the bank joke is a mild smile",
        (10, 8, 8, 8, 8),
    ),
    (
        "Why own a whole iceberg when you can own its best cube? One "
        "cube, zero upkeep, every penguin on the berg already jealous "
        "\u2014 a timeshare where someone else did the paperwork.",
        "the timeshare twist is original, but the joke is about "
        "paperwork, not about the penguin, so the laugh is thin",
        (10, 8, 8, 8, 8),
    ),
]


def total(candidate):
    """Sum a candidate's five sub-scores; ties go to the earlier draft."""
    return sum(candidate[2])


BEST = max(
    CANDIDATES,
    key=lambda candidate: (total(candidate), -CANDIDATES.index(candidate)),
)
LINE = BEST[0]

# The gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters,
# not only white space, a single line.
assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} characters"
assert "\n" not in LINE and LINE.strip() == LINE


def main() -> None:
    if os.path.isdir("/output"):
        out_dir = "/output"
    else:
        out_dir = "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    # The grader reads the output as a different user: keep it readable.
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
