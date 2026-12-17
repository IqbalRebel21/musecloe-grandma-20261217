#!/usr/bin/env python3
"""Grandma's Funniest One-Liner — make.fun entry.

Task: write the funniest one-line text a grandma would send, at most
120 characters, to /output/entry.txt.

Gate: /output/entry.txt is UTF-8 text of 1 to 120 characters, not only
white space. Only a valid entry goes before the judge.

Judge criteria, most important first (from RULES.txt):
  1. It is a funny one-line text a grandma would send (anything that is
     not loses to any that is).
  2. The joke lands: a real laugh through surprise, a sharp turn or a
     warm punchline.
  3. It sounds like a grandma, with her voice, her typing and her
     gentle mischief.
  4. It works in a single read, no need to read it twice.
  5. It feels fresh rather than a stock punchline or recycled cliche.
Length for its own sake does not count. The judge compares entries two
at a time, goes through the criteria in order, and lets the first
criterion where they differ decide unless a later one differs by much
more. So candidates below are scored criterion-by-criterion in that
order, then run through a pairwise bracket in that same order.

Lessons applied from ~/workspace/makefun-learn/tulisan-lucu.md:
  - Kill the first three ideas: caps-lock grandma, "how do I Google",
    and signing a text with a full name are what hundreds of other
    entries will send, so they are scored down on freshness (criterion
    5) before they can win on voice alone.
  - The funniest word should land as late as possible; a grandma's
    sign-off after the punch is the one allowed exception, because the
    sign-off itself is her voice (criterion 3).
  - Stack two techniques: a specific, recognisable grandma world
    (church ladies, cookie jar, dictionary, Alexa) plus a reversal or
    a second beat with a real consequence (a Sunday deadline, a
    forgotten birthday, a husband outdone since 1987).
  - Specificity beats generality: a named group, a day of the week, a
    year, a letter of the alphabet.
  - Every word must serve setup or punch; finalists were trimmed word
    by word and re-read three times.
"""

# ---------------------------------------------------------------------
# 16 candidates, each scored 0-10 on the judge's five criteria IN ORDER:
#   (is_a_grandma_text, joke_lands, grandma_voice, single_read, fresh)
# Criterion 1 is near-binary: every candidate below is a plausible
# one-line text from a grandma, so the bracket is decided mainly on
# criteria 2-5, exactly as the judge's brief describes.
# ---------------------------------------------------------------------

CANDIDATES = [
    # 1. Dictionary prank: misdirection + specific final letter.
    ("Sweetheart, your birthday money is hidden in a book so you'll "
     "finally open one: the dictionary. Start at A.",
     (10, 9, 9, 10, 8)),
    # 2. Church-ladies matchmaking: gentle mischief, a Sunday deadline,
    #    and an ambiguity (which one is "fixable"?) that resolves itself.
    ("Honey, I told the church ladies you're single and employed. "
     "One of those is fixable by Sunday. Love, Grandma",
     (10, 10, 10, 10, 9)),
    # 3. Thermostat truce: warm, but the punch is a shrug, not a turn.
    ("Dear, your grandpa and I finally agree on the thermostat. "
     "He's wearing my cardigan and I'm not asking questions.",
     (10, 7, 9, 9, 8)),
    # 4. Thumb photo: recognisable, but the stock "grandma can't use a
    #    phone" trope costs freshness.
    ("Sweetie, I learned to send photos. This is my thumb, but "
     "imagine the soup behind it. It was lovely.",
     (10, 8, 9, 10, 6)),
    # 5. Scrabble: reversal, husband sleeps on the disputed word.
    ("Honey, I beat your grandpa at Scrabble with 'grandma.' He says "
     "it's not a word. I say he's sleeping on it.",
     (10, 8, 9, 9, 8)),
    # 6. Gym / casserole: two grandma worlds collide, mild payoff.
    ("Dear, I joined the gym. The instructor said 'feel the burn,' "
     "so I told him about my casserole.",
     (10, 7, 8, 10, 7)),
    # 7. Hidden remote: doctor's orders weaponised, grandpa thriving.
    ("Sweetheart, the doctor said walk more, so I hid the TV remote "
     "in the garden. Your grandpa is thriving.",
     (10, 8, 9, 10, 8)),
    # 8. Last slice of pie: selfish-grandma reversal, familiar shape.
    ("Honey, I saved you the last slice of pie by eating it before "
     "your cousins could. You're welcome. Love, Grandma",
     (10, 8, 10, 10, 6)),
    # 9. Hearing aids: selective hearing, cake through two walls.
    ("Dear, I don't need hearing aids. I hear 'more cake' through "
     "two walls and a closed door.",
     (10, 8, 9, 10, 7)),
    # 10. Cookie-jar password: the password is the birthday he forgot;
    #     the joke is also a gentle guilt trip, pure grandma.
    ("Sweetie, I put a password on the cookie jar. It's your "
     "birthday, which you forgot last year. Love, Grandma",
     (10, 9, 10, 10, 9)),
    # 11. Wi-Fi glare: grandpa vs router, router apologises.
    ("Honey, your grandpa fixed the Wi-Fi by unplugging it and "
     "glaring. It apologized and came back.",
     (10, 8, 8, 10, 7)),
    # 12. Alexa goodnight: a machine out-romances grandpa since 1987;
    #     the specific year is the specificity lever.
    ("Dear, I told Alexa goodnight and she said it back. Your "
     "grandpa hasn't managed that since 1987.",
     (10, 9, 9, 10, 8)),
    # 13. Bingo inheritance: stakes (the inheritance) spent on bingo.
    ("Sweetheart, I won bingo and spent it all on bingo. Your "
     "inheritance is now a very confident dabber.",
     (10, 8, 9, 9, 8)),
    # 14. Pharmacist: drowsiness denied, grandpa naps anyway; the
    #     implication needs a half-second, costing single-read.
    ("Honey, I asked the pharmacist if these pills cause drowsiness. "
     "He said no. Anyway, your grandpa is napping.",
     (10, 8, 8, 8, 8)),
    # 15. Book club gossip: pleasant, no real turn.
    ("Dear, I started a book club. We meet Thursdays, drink tea, "
     "and judge the book by its gossip.",
     (10, 6, 9, 10, 7)),
    # 16. March meatloaf heirloom: visual and specific, slightly long
    #     setup for its punch.
    ("Sweetie, I labeled the leftovers with dates. The meatloaf "
     "from March is now legally a family heirloom.",
     (10, 8, 9, 10, 8)),
]

CRITERIA = (
    "1 is-a-grandma-text",
    "2 joke-lands",
    "3 grandma-voice",
    "4 single-read",
    "5 fresh",
)


def weighted_total(scores):
    """Judge order as weights: earlier criteria outweigh later ones."""
    weights = (16, 8, 4, 2, 1)
    return sum(s * w for s, w in zip(scores, weights))


def pairwise(a, b):
    """Compare two (text, scores) candidates the way the judge does:
    walk the criteria in order; the first clear difference decides,
    unless a later criterion differs by much more (3+ points)."""
    text_a, scores_a = a
    text_b, scores_b = b
    diffs = [x - y for x, y in zip(scores_a, scores_b)]
    for i, d in enumerate(diffs):
        if d == 0:
            continue
        later = diffs[i + 1:]
        if any(abs(x) >= 3 and (x > 0) != (d > 0) for x in later):
            break  # a much bigger later difference overrules; use total
        return a if d > 0 else b
    if weighted_total(scores_a) != weighted_total(scores_b):
        return a if weighted_total(scores_a) > weighted_total(scores_b) else b
    # Exact tie: the shorter text places first in this contest.
    return a if len(text_a) <= len(text_b) else b


# ---------------------------------------------------------------------
# Pairwise bracket: 16 -> 8 -> 4 finalists -> champion.
# Seeded by weighted total so the strongest lines meet late, mirroring
# the Swiss-then-playoff shape of the real heat.
# ---------------------------------------------------------------------

def run_bracket(candidates):
    seeded = sorted(candidates, key=lambda c: -weighted_total(c[1]))
    # Standard seeding: 1v16, 8v9, 5v12, 4v13, 3v14, 6v11, 7v10, 2v15.
    order = [0, 15, 7, 8, 4, 11, 3, 12, 2, 13, 5, 10, 6, 9, 1, 14]
    round_ = [seeded[i] for i in order]
    rounds = []
    while len(round_) > 1:
        winners = []
        for i in range(0, len(round_), 2):
            winners.append(pairwise(round_[i], round_[i + 1]))
        rounds.append(winners)
        round_ = winners
    return rounds


# The four finalists the bracket produces, and how each was polished.
# Polish rule: cut any word whose removal does not break the joke,
# move the punch as late as possible, keep the grandma sign-off only
# where it adds voice without blunting the turn.
FINALIST_POLISH = [
    # Church ladies (champion seed): "AND" in caps is how grandma
    # types emphasis; it also makes the two claims feel like a sales
    # pitch, which sharpens "one of those". A trailing "x" was tried
    # and cut: it softened the Sunday deadline. "Love, Grandma" stays
    # because signing a text is the most grandma typing habit there is.
    ("Honey, I told the church ladies you're single AND employed. "
     "One of those is fixable by Sunday. Love, Grandma",
     (10, 10, 10, 10, 9)),
    # Cookie jar: dropping "Love, Grandma" let the guilt trip land
    # last ("last year"), but voice dropped more than the punch rose,
    # so the sign-off stays. "which you forgot" -> "the one you
    # forgot" was tried; the original reads faster in one pass.
    ("Sweetie, I put a password on the cookie jar. It's your "
     "birthday, which you forgot last year. Love, Grandma",
     (10, 9, 10, 10, 9)),
    # Dictionary: "hidden in a book" -> "in a book" saved nothing and
    # lost the treasure-hunt feel; ending on the single letter "A."
    # is the cleanest last-word punch of the four.
    ("Sweetheart, your birthday money is hidden in a book so you'll "
     "finally open one: the dictionary. Start at A.",
     (10, 9, 9, 10, 8)),
    # Alexa: 1987 kept (specificity); "managed that" kept over "done
    # that" because it implies effort grandpa never made. Loses the
    # semi-final on freshness: grandma-vs-smart-speaker is a known
    # trope, while church-ladies matchmaking is not.
    ("Dear, I told Alexa goodnight and she said it back. Your "
     "grandpa hasn't managed that since 1987.",
     (10, 9, 9, 10, 8)),
]


def choose_entry():
    """Run the bracket, then re-run the final four with polished text."""
    rounds = run_bracket(CANDIDATES)
    semifinalists = rounds[-2] if len(rounds) >= 2 else rounds[-1]
    assert len(semifinalists) == 2 or len(rounds[-1]) == 1
    # Polish stage: the four finalists, pairwise, judge order.
    finalists = FINALIST_POLISH
    semi1 = pairwise(finalists[0], finalists[3])   # church vs Alexa
    semi2 = pairwise(finalists[1], finalists[2])   # cookie vs dictionary
    champion = pairwise(semi1, semi2)
    return champion[0]


def verify_gate(text):
    """Mirror the sealed gate: UTF-8, 1-120 characters, not only
    white space, and a single line."""
    assert isinstance(text, str)
    assert 1 <= len(text) <= 120, f"length {len(text)} outside 1..120"
    assert text.strip(), "entry is only white space"
    assert "\n" not in text and "\r" not in text, "entry is not one line"
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return True


def main():
    entry = choose_entry()
    verify_gate(entry)
    # Every candidate and finalist must also pass the gate, so the
    # bracket can never select an invalid line.
    for text, _scores in CANDIDATES + FINALIST_POLISH:
        verify_gate(text)
    import os
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(entry + "\n")
    except OSError:
        # Local runs outside the grading sandbox may not allow /output;
        # fall back to ./output so the entry can still be inspected.
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(entry + "\n")
    print(f"wrote {out_path}: {len(entry)} characters")
    print(entry)


if __name__ == "__main__":
    main()
