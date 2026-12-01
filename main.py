#!/usr/bin/env python3
"""Sell ice to a penguin, in one line, written to /output/entry.txt.

Entry for make.fun's "Sell Ice to a Penguin in One Line" bounty. The
program holds a small workshop of candidate pitch lines, scores each
against the judge's brief -- one line that pitches ice to a penguin,
funnier on a first read, convincing enough that the sale could happen,
original, and spending its 199 characters well -- and writes the best one
to /output/entry.txt, exactly as the competition's program/v1 harness
expects.
"""

import os

# Candidates: (line, why it scores the way it does, sub-scores in the
# brief's own order: pitches ice to a penguin, funnier, more convincing,
# more original, spends its characters well).
# The brief warns against the moves a hundred other lines will reach for:
# snow, cold and fish jokes. So the pitch sells status and scarcity, not
# temperature: the neighbours' envy, and a walrus who already bought two.
CANDIDATES = [
    (
        "Forget the colony gossip \u2014 this cube is hand-carved, "
        "maintenance-free, and guaranteed to make the neighbours ask "
        "where you got it. The walrus already bought two.",
        "best: a reason to want it (status), a clean setup, and the "
        "walrus turns the sale into a fact, with no snow, cold or fish",
        (10, 9, 9, 10, 9),
    ),
    (
        "Why waddle to the water every day when this cube comes to you? "
        "One cube, zero effort, and your neighbours will think you "
        "hired staff.",
        "convenience plus status is convincing, but the question setup "
        "spends characters asking instead of selling",
        (10, 8, 9, 8, 8),
    ),
    (
        "This isn't ice. It's a portable VIP lounge for your feet, "
        "pre-chilled, zero maintenance, and every penguin in the colony "
        "is already asking where you got it.",
        "the VIP lounge is a fun image, but 'pre-chilled' is the cold "
        "joke the brief warns against, in a new coat",
        (10, 8, 7, 6, 8),
    ),
    (
        "Limited edition: hand-carved, glacier-free, and guaranteed to "
        "make the other penguins ask where you got it. Act now \u2014 "
        "the walrus already bought two.",
        "the walrus turn works, but 'glacier-free' is still a cold joke, "
        "and 'limited edition' is ad copy, not a pitch",
        (10, 7, 7, 6, 7),
    ),
    (
        "Your iceberg is melting, friend \u2014 buy my ice now and "
        "you'll be the only penguin on the block with a backup plan and "
        "a cocktail.",
        "the melting iceberg is a climate gag about cold, and the "
        "cocktail is a wink, not a reason to buy",
        (9, 7, 6, 5, 7),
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
