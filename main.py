#!/usr/bin/env python3
"""One-Line Laugh-Off entry.

Writes exactly one funny line to /output/entry.txt.

Judge criteria, in order (weights 5/4/3/2/1):
  1. genuinely funny
  2. the laugh: how hard and how suddenly the line lands on a cold read
  3. surprise: the turn or twist the reader did not see coming
  4. economy: every word earning its place, nothing left to trim
  5. freshness: an idea not heard before, rather than a recycled setup

Gate: /output/entry.txt must be UTF-8 text of 1-200 characters,
not only whitespace, a single line.
"""

# ---------------------------------------------------------------------------
# 10 fresh candidate one-liners, written for this bounty.
# Each scored 0-5 on the judge's criteria, in the judge's own order.
# ---------------------------------------------------------------------------

CANDIDATES = [
    # (text, funny, laugh, surprise, economy, freshness)
    (
        "I asked the chatbot for a human and it transferred me "
        "to another chatbot named Kevin.",
        5, 5, 5, 5, 4,
    ),
    (
        "I put my phone on Do Not Disturb and it immediately "
        "notified me that Do Not Disturb was on.",
        5, 5, 4, 5, 4,
    ),
    (
        "I installed a meditation app and it now sends me 14 "
        "notifications a day telling me to stop checking my phone.",
        4, 4, 4, 4, 4,
    ),
    (
        "I said 'Hey Siri' in a meeting and five phones, a watch, "
        "and one very confused intern all answered.",
        5, 4, 5, 4, 3,
    ),
    (
        "My bank emailed 'We miss you' after charging me $12 a "
        "month for the privilege of being missed.",
        5, 4, 4, 5, 4,
    ),
    (
        "I told my AI assistant to remind me to relax, and it "
        "scheduled a meeting titled 'Relax' with a 15-minute agenda.",
        4, 4, 4, 3, 3,
    ),
    (
        "The self-checkout asked if I needed help, then froze, "
        "then called an employee to help me help myself.",
        4, 4, 3, 4, 3,
    ),
    (
        "My smart speaker answered a question nobody asked, then "
        "played an ad for the thing I was only thinking about.",
        3, 3, 3, 3, 3,
    ),
    (
        "I cleaned my room so the cleaning robot wouldn't judge me, "
        "and it still beeped at the dust like a disappointed dad.",
        4, 4, 4, 3, 4,
    ),
    (
        "My GPS took me past my ex's house on the fastest route, "
        "so now I know it reads my search history too.",
        4, 4, 4, 4, 3,
    ),
]

WEIGHTS = (5, 4, 3, 2, 1)  # funny, laugh, surprise, economy, freshness
MAX_SCORE = 5 * sum(WEIGHTS)  # 75


def score(candidate):
    """Weighted total for one candidate tuple."""
    text, *marks = candidate
    return sum(m * w for m, w in zip(marks, WEIGHTS))


def rank():
    """Candidates sorted best-first by weighted score, then by length."""
    scored = [(score(c), c[0]) for c in CANDIDATES]
    scored.sort(key=lambda item: (-item[0], len(item[1])))
    return scored


# ---------------------------------------------------------------------------
# Winner selection, gate validation, and output.
# ---------------------------------------------------------------------------

WINNER = rank()[0][1]  # highest-scoring line: the chatbot named Kevin


def validate(text):
    """The competition gate: UTF-8, 1-200 chars, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    if not (1 <= len(text) <= 200):
        raise ValueError(f"entry is {len(text)} chars, gate is 1-200")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # must be valid UTF-8
    return text


def main():
    line = validate(WINNER)
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)
    print(f"wrote {len(line)} chars to /output/entry.txt")
    print(line)


if __name__ == "__main__":
    for total, line in rank():
        print(f"{total:>3}/{MAX_SCORE}  ({len(line)} chars)  {line}")
    main()
