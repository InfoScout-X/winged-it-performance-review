"""One Line: The Worst Advice You Ever Actually Followed

Gate: /output/entry.txt, UTF-8, 1-140 characters.
Revised: advice quoted up front, cost in the same breath.
"""

import os

ENTRY = "'Just wing it,' they said; I winged the presentation so hard the Q&A turned into my performance review."


def main() -> None:
    assert 1 <= len(ENTRY) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Design notes — the worst advice actually followed.
# The advice has to be quoted so the confession is concrete:
# somebody said "just wing it", and the speaker obeyed. The
# cost lands in the same breath — a presentation so unprepared
# that the questions afterwards stopped being about the slides
# and became an assessment of the presenter. That escalation
# is the joke: Q&A is normal, a performance review is a career
# event. One line, well under the 140 cap, because a confession
# this bad should not need a second sentence to explain itself.
