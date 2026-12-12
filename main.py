#!/usr/bin/env python3
"""Make.fun entry v3: "Your Instant Noodles' One-Line Yelp Review of
Your Life Choices".

Why v3 exists: v2 fell from round 3 rank 332/2875 through 688/3181
to 1886/3457 in round 5. Sliced by the judge's criteria in order
(eval-frameworks), v2's stars and packet voice were fine, but its
detail was generic kitchen fact (a fork, three minutes) with no
life-choice stakes, and its payoff praised him — "the first deadline
he's met all semester" is a compliment wearing a two-star rating, so
the complaint never landed and no reader felt seen. v3 keeps what
worked (stars explained inside the voice, packet speaking throughout)
and replaces the turn: he is on the phone to his mother, claiming to
be eating well, over the packet that is his fourth dinner this week.
The payoff is a complaint again, and it arrives as the consequence
of the quoted lie.

First draft of the v3 line (copywriter: 25 candidates drafted in
CANDIDATES-v3.md, winners hide in 15-25; this was candidate 15):

    ★★☆☆☆ One star for finding a fork, one for telling his mother
    'eating well' at 2:11 a.m. — over me, his fourth dinner this
    week. We are both being lied to.

Second editing pass (genuine restructure, copywriter 5-pass edit,
passes in order): structure — rating explained, quoted lie, verdict
last was already right, so the parts were kept and re-jointed only;
cuts — "finding a fork" became "the fork", v2's wording was dead
weight and the shorter phrase gives the mother clause more room;
clarity — "over me, his fourth dinner this week" shows the lie
instead of explaining it, so no clause had to spell out the gap;
voice — read aloud, "We are" sounds written, "We're" is how the
packet would actually say it, and the contraction puts packet and
mother on the same side of the lie; power — "both being lied to"
is the single payoff and it only works because the quote set it up,
which is what criterion 5 asks for. Final line, inside the
199-character gate:

    ★★☆☆☆ One star for the fork, one for telling his mother
    'eating well' at 2:11 a.m. — over me, his fourth dinner this
    week. We're both being lied to.

Why it beats v2, criterion by criterion in judge order: (1) stars
explained in the voice, same as v2; (2) "me" and "We're" keep the
packet speaking, same as v2; (3) 2:11 a.m., a fork, a fourth dinner,
and an exact quoted lie — sharper than v2's generic instructions;
(4) the mother on the phone is a turn neither the brief's examples
nor v2 make; (5) one payoff, a complaint this time, landing as the
consequence of the quote.

One packet, one file: write a single line of plain text to
/output/entry.txt and nothing else, after checking it against the
competition gate (1-199 chars, one line, UTF-8).
"""

import sys
from pathlib import Path

MAX_CHARS = 199
OUTPUT_PATH = Path("/output/entry.txt")

# The review in its three Yelp parts, in the order the judge weighs
# them: the rating explained star by star, the scene that earns it
# (the quoted lie, told over the packet), then the verdict. Naming
# each part keeps the payoff last and makes each part editable
# without touching the others.
RATING = (
    "★★☆☆☆ One star for the fork, one for telling his mother "
    "'eating well' at 2:11 a.m."
)
SCENE = "— over me, his fourth dinner this week."
VERDICT = "We're both being lied to."


def build_entry() -> str:
    """Join rating, scene, verdict with single spaces, payoff last."""
    return " ".join((RATING, SCENE, VERDICT))


ENTRY = build_entry()


def validate_entry(text: str) -> None:
    problems = []
    if not text or text != text.strip():
        problems.append("entry must be non-empty with no surrounding whitespace")
    if len(text) > MAX_CHARS:
        problems.append(f"entry is {len(text)} chars, over the {MAX_CHARS}-char gate")
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    # Judge criterion 1: the star rating is worked into the voice, so
    # refuse to write a review that lost its stars in an edit.
    if not text.startswith("★"):
        problems.append("entry must open with its star rating")
    # Judge criterion 2: the packet speaks in first person; a rewrite
    # that drops it has slid into a human narrator.
    if " me" not in text and "We're" not in text:
        problems.append("entry must speak from inside the packet")
    # Criteria 3-5, locked after the reviser pass: the quoted lie and
    # the fourth dinner are the concrete detail and the turn, and the
    # verdict must stay last so the complaint lands as its consequence.
    if "'eating well'" not in text or "fourth dinner" not in text:
        problems.append("entry must keep the quoted lie and fourth dinner")
    if not text.endswith(VERDICT):
        problems.append("entry must end on the verdict, payoff last")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("entry must be valid UTF-8 text")
    if problems:
        sys.exit("; ".join(problems))


def main() -> None:
    validate_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
