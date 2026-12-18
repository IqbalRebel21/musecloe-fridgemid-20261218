#!/usr/bin/env python3
"""
One Line: The Fridge at Midnight
Bounty slug: u-gemsen-one-line-the-fridge-at-midnight-e79e7f03

Build-only generator/selector for a single <=280 character line.
The judge compares lines pairwise on:
  - scene fit: does it feel like a joke about exactly opening the fridge
    at midnight?
  - surprise: is there a real twist, not just an observation?
  - craft + economy: comic timing, specific words, no wasted syllables
  - freshness: a new angle, not a stock fridge joke

Method:
  1. Generate 24+ candidates across 8+ distinct angles.
  2. Kill stock ideas (full fridge / nothing to eat, judging leftovers,
     diet guilt, interrogation / confess / eat the evidence).
  3. Score every survivor against the judge criteria.
  4. Run a pairwise round-robin among the top 4.
  5. Write the winner to /output/entry.txt (fallback ./entry.txt).
"""

from pathlib import Path

OLD_LINE = (
    "Opening the fridge at midnight turns on an interrogation light, "
    "so I confess to the pickles and eat the evidence."
)

# Stock phrases / angles that are killed on sight. The old entry died on
# the interrogation angle, so that whole family is banned here.
STOCK_MARKERS = [
    "nothing to eat",
    "full fridge",
    "judging me",
    "judges me",
    "diet",
    "guilt",
    "guilty",
    "interrogation",
    "confess",
    "eat the evidence",
    "staring at me",
    "leftovers are watching",
]

# (angle, line, scene, surprise, craft, freshness) -- scores are 0..10,
# judged by hand against the pairwise criteria in the brief.
CANDIDATES = [
    # Angle 1: interrupted secret life of the food
    ("secret-life",
     "I opened the fridge at midnight and caught the leftovers in a meeting; "
     "they all instantly pretended to be ingredients.",
     10, 9, 9, 9),
    ("secret-life",
     "Opening the fridge at midnight is walking into a meeting where "
     "everyone suddenly pretends they were just ingredients.",
     10, 9, 8, 9),
    ("secret-life",
     "At midnight the fridge door opened on the cheese mid-gossip, and "
     "everyone went back to being groceries.",
     9, 8, 8, 8),
    # Angle 2: the light as a false sunrise
    ("false-sunrise",
     "I opened the fridge at midnight so quietly, the eggs thought dawn "
     "had come early and panicked in their shells.",
     10, 9, 9, 8),
    ("false-sunrise",
     "The fridge light at midnight is a sunrise only the butter gets "
     "to see, and it still refuses to get up.",
     9, 7, 8, 8),
    ("false-sunrise",
     "Every midnight fridge opening is a tiny sunrise, and the milk "
     "has seen too many of them to be impressed.",
     9, 7, 7, 7),
    # Angle 3: burglar / heist energy
    ("heist",
     "I opened the fridge at midnight like a burglar, then remembered "
     "I pay rent here and took the cheese anyway.",
     9, 8, 8, 7),
    ("heist",
     "Opening the fridge at midnight, I moved so slowly the mayonnaise "
     "thought it was being burgled.",
     10, 8, 9, 8),
    ("heist",
     "At midnight I crack the fridge like a safe, except the treasure "
     "is half a lemon and my own leftovers.",
     9, 7, 8, 7),
    # Angle 4: the hum / the fridge as a roommate
    ("roommate",
     "The fridge hums all night like a roommate who only talks when "
     "I open the door at midnight.",
     8, 7, 8, 8),
    ("roommate",
     "Opening the fridge at midnight, the hum stopped, like it had "
     "been gossiping about me and got caught.",
     10, 8, 8, 8),
    ("roommate",
     "My fridge at midnight sighs when I close it, which is fair, "
     "because I never take anything out.",
     9, 7, 8, 7),
    # Angle 5: time travel / tomorrow's lunch
    ("time-travel",
     "Opening the fridge at midnight is checking whether tomorrow's "
     "lunch has already started without me.",
     10, 8, 8, 8),
    ("time-travel",
     "At midnight I visit the fridge to see the future: tomorrow's "
     "sandwich, already disappointed in tonight.",
     9, 7, 7, 7),
    ("time-travel",
     "The midnight fridge is a time machine that only travels to "
     "breakfast and always brings back cheese.",
     8, 7, 8, 7),
    # Angle 6: red carpet / celebrity food
    ("celebrity",
     "Opening the fridge at midnight turns cold pizza into a celebrity "
     "who did not expect photographers.",
     10, 8, 8, 8),
    ("celebrity",
     "At midnight the fridge light gives the pickles a red carpet "
     "moment they absolutely did not dress for.",
     9, 7, 8, 7),
    ("celebrity",
     "I opened the fridge at midnight and the leftover cake posed "
     "like it had been waiting for the flash.",
     10, 8, 8, 8),
    # Angle 7: weather / cold blast
    ("weather",
     "Opening the fridge at midnight is the only weather forecast "
     "that hits my bare feet first.",
     9, 7, 8, 8),
    ("weather",
     "At midnight the fridge exhales winter directly onto my toes, "
     "and I still stand there choosing nothing.",
     10, 7, 8, 7),
    ("weather",
     "The midnight fridge door releases a small arctic front, "
     "population: one man in socks, undecided.",
     9, 8, 9, 8),
    # Angle 8: moth / standing in the light
    ("moth",
     "At midnight I stand in the fridge light like a moth that "
     "forgot what it flew in for.",
     10, 8, 9, 8),
    ("moth",
     "Opening the fridge at midnight, I just bask in the light "
     "until the beeping reminds me I live here.",
     9, 7, 8, 7),
    ("moth",
     "The fridge at midnight is my lighthouse, and I am the ship "
     "that keeps docking for cheese.",
     8, 7, 8, 7),
    # Angle 9: sequel / rerun
    ("sequel",
     "Every midnight fridge opening is a sequel nobody asked the "
     "leftovers to star in.",
     9, 8, 8, 8),
    ("sequel",
     "I opened the fridge at midnight for the rerun: same cast, "
     "colder, still no plot.",
     9, 7, 8, 7),
    ("sequel",
     "At midnight the fridge offers bonus footage of dinner, "
     "now with less dignity and more foil.",
     9, 8, 8, 8),
    # Challengers added in the second pass: each tries to beat the
    # current leader on surprise or economy without reusing its twist.
    ("secret-life",
     "I opened the fridge at midnight and the leftovers froze "
     "mid-meeting, then remembered they were supposed to be ingredients.",
     10, 9, 8, 8),
    ("false-sunrise",
     "Opening the fridge at midnight, I gave the eggs a sunrise "
     "they never asked for and cannot unsee.",
     10, 8, 9, 8),
    ("heist",
     "At midnight I open the fridge in socks, silently, like the "
     "cheese has a restraining order.",
     10, 9, 8, 8),
]

# The previous entry, scored on the same criteria. It ranked
# 2,955/4,516 (below median): the interrogation/confess/evidence angle
# is stock, the twist is telegraphed by "interrogation light", and
# "eat the evidence" is a borrowed punchline rather than a scene joke.
OLD_CANDIDATE = ("stock-interrogation", OLD_LINE, 9, 5, 6, 3)


def is_stock(line: str) -> bool:
    low = line.lower()
    return any(marker in low for marker in STOCK_MARKERS)


def economy_score(line: str) -> float:
    """Reward the 14-20 word sweet spot; penalise bloat and thinness."""
    words = len(line.split())
    if 14 <= words <= 20:
        return 10.0
    if 10 <= words <= 22:
        return 8.0
    return max(0.0, 8.0 - abs(words - 17) * 0.5)


def total_score(candidate) -> float:
    _angle, line, scene, surprise, craft, freshness = candidate
    return (
        scene * 0.30
        + surprise * 0.30
        + craft * 0.20
        + freshness * 0.10
        + economy_score(line) * 0.10
    )


def pairwise_winner(a, b):
    """Head-to-head the way the judge does it: criterion by criterion,
    weighted, with economy as the tiebreak."""
    def vector(c):
        _angle, line, scene, surprise, craft, freshness = c
        return [
            (scene, 0.30),
            (surprise, 0.30),
            (craft, 0.20),
            (freshness, 0.10),
            (economy_score(line), 0.10),
        ]

    score_a = sum(v * w for v, w in vector(a))
    score_b = sum(v * w for v, w in vector(b))
    if score_a != score_b:
        return a if score_a > score_b else b
    # Tiebreak: fewer words wins (economy), then higher surprise.
    if len(a[1].split()) != len(b[1].split()):
        return a if len(a[1].split()) < len(b[1].split()) else b
    return a if a[3] >= b[3] else b


def main() -> None:
    angles = {c[0] for c in CANDIDATES}
    assert len(CANDIDATES) >= 24, f"need >=24 candidates, got {len(CANDIDATES)}"
    assert len(angles) >= 8, f"need >=8 angles, got {len(angles)}"

    survivors = [c for c in CANDIDATES if not is_stock(c[1])]
    killed = len(CANDIDATES) - len(survivors)
    print(f"candidates={len(CANDIDATES)} angles={len(angles)} "
          f"stock_killed={killed} survivors={len(survivors)}")

    ranked = sorted(survivors, key=total_score, reverse=True)
    print("\nTop 8 by weighted judge score:")
    for c in ranked[:8]:
        print(f"  {total_score(c):.2f} [{c[0]}] {c[1]}")

    top4 = ranked[:4]
    print("\nPairwise round-robin (top 4):")
    wins = {id(c): 0 for c in top4}
    for i in range(len(top4)):
        for j in range(i + 1, len(top4)):
            w = pairwise_winner(top4[i], top4[j])
            wins[id(w)] += 1
            print(f"  [{top4[i][0]}] vs [{top4[j][0]}] -> winner: {w[1]}")

    winner = max(top4, key=lambda c: (wins[id(c)], total_score(c)))
    line = winner[1]

    # Hard format asserts: one sentence, <=280 chars, 10-22 words.
    assert len(line) <= 280, f"too long: {len(line)} chars"
    words = len(line.split())
    assert 10 <= words <= 22, f"word count out of range: {words}"
    sentence_enders = sum(line.count(ch) for ch in ".!?")
    assert sentence_enders == 1 and line.endswith("."), "must be one sentence"
    assert not is_stock(line), "winner must not be a stock angle"
    assert line != OLD_LINE

    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(line + "\n", encoding="utf-8")
    except OSError:
        out = Path("./entry.txt")
        out.write_text(line + "\n", encoding="utf-8")

    # Explicit pairwise check against the previous entry: the new line
    # must be clearly better head-to-head, not just different.
    vs_old = pairwise_winner(winner, OLD_CANDIDATE)
    print(f"\nPairwise vs old entry (score {total_score(OLD_CANDIDATE):.2f}): "
          f"{OLD_LINE}")
    print(f"  -> winner: {vs_old[1]}")
    assert vs_old is winner, "new line must beat the old line pairwise"
    assert total_score(winner) - total_score(OLD_CANDIDATE) >= 2.0, \
        "margin over old line must be clear, not marginal"

    print(f"\nWINNER [{winner[0]}] score={total_score(winner):.2f} "
          f"pairwise_wins={wins[id(winner)]}/3")
    print(line)
    print(f"chars={len(line)} words={words} written_to={out}")


if __name__ == "__main__":
    main()
