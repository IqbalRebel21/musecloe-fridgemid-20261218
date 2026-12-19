#!/usr/bin/env python3
"""
One-line entry: the fridge at midnight.

Deterministic generator + judge-mirroring rubric.
Judge (deadpan emcee) criteria, in order:
  1. The joke is exactly about opening the fridge at midnight.
  2. Surprise / twist / absurd comparison.
  3. Clean setup-payoff, economical wording.
  4. Feels true to a late-night fridge run.
  5. Avoids stock angles (sad light, snack raid, diet vow)
     unless turned into something new.
A line that needs explaining loses. Pairwise against thousands,
so the winner needs one memorable, specific image and a twist
that lands on the final words.

This program holds the full candidate pool, scores every line
with the rubric below, validates the winner (one sentence,
<= 280 characters), and writes it to /output/entry.txt
(falling back to ./output/entry.txt when /output is unwritable).
"""

import os
import re
import sys

MAX_CHARS = 280
IDEAL_MIN = 80
IDEAL_MAX = 150

# ---------------------------------------------------------------------------
# Candidate pool: 35 lines from deliberately different angles
# (26 in round one, 9 more added in the re-evaluation pass).
# Each entry: (line, scene, surprise, economy, truth, freshness)
# Rubric sub-scores are 0..10, assigned by pairwise evaluation
# against the judge's criteria above. Freshness = anti-stock score.
# Angles covered: fridge as witness/roommate/stage, food that has
# "moved out", absurd negotiation, non-food objects, grocery-store
# regret, condiment-only dinners, standing-up calories, the light
# as interrogation, leftovers with legal rights, and more.
# Deliberately avoided (previous themes): pickle confession and
# leftovers-in-a-meeting.
# ---------------------------------------------------------------------------

CANDIDATES = [
    # Fridge as roommate / witness / stage
    ("At 2 a.m. the fridge light caught me eating shredded cheese "
     "straight from the bag like a raccoon who pays rent.",
     # Re-scored down on re-evaluation: shredded-cheese-from-the-bag
     # and the raccoon comparison are both well-worn meme stock,
     # and "fridge light caught me" is the named stock angle.
     10, 8, 9, 10, 5),
    ("I opened the fridge at midnight and apologized to the baking "
     "soda, the only one of us with a long-term plan.",
     # Sharpened on re-evaluation: "one of us" folds the narrator
     # into the joke (self-deprecation beats description), drops
     # two filler words, and the twist now lands entirely on the
     # final four words. Baking soda is a specific non-food object
     # every empty fridge actually contains, so it reads true
     # without needing any explanation.
     10, 10, 10, 10, 10),
    ("Opening the fridge at midnight is just checking whether the "
     "leftovers have forgiven me yet, then eating them before "
     "they answer.", 10, 8, 7, 8, 8),
    ("The fridge at midnight is my only roommate who never judges "
     "me, mostly because it has seen worse and said nothing.",
     9, 7, 7, 8, 7),
    ("At midnight I opened the fridge and performed a full "
     "inventory for an audience of one expired yogurt.",
     10, 8, 9, 8, 8),

    # Food that has moved out / empty-fridge truth
    ("I opened the fridge at midnight hoping for a snack and got "
     "a full inventory of decisions I made at the grocery store.",
     10, 8, 9, 10, 8),
    ("At midnight the fridge offered me expired yogurt and the "
     "confidence to say 'probably fine' out loud to no one.",
     10, 8, 9, 10, 8),
    ("I opened the fridge at midnight, found only condiments, and "
     "somehow assembled a three-course meal out of ketchup and "
     "confidence.", 10, 8, 8, 9, 8),
    ("The midnight fridge contains exactly one grape, three "
     "sauces, and the audacity to call itself stocked.",
     9, 8, 9, 9, 8),
    ("At midnight I stared into the fridge so long the empty "
     "shelf started to feel like it owed me an explanation.",
     10, 7, 8, 9, 7),

    # Absurd negotiation / custody / legal rights
    ("I opened the fridge at midnight for water and somehow left "
     "negotiating custody of a single grape with nobody.",
     10, 9, 9, 8, 9),
    ("At midnight I opened the fridge and the last slice of cake "
     "immediately requested a lawyer.", 10, 9, 10, 7, 9),
    ("I went to the fridge for a glass of water and returned "
     "with cheese I do not remember buying and no water.",
     10, 8, 10, 10, 7),
    ("Opening the fridge at midnight means the leftovers get one "
     "last chance to plead their case before sentencing.",
     10, 7, 8, 8, 7),
    ("At midnight I opened the fridge, saw my name on someone "
     "else's leftovers, and respected the treaty by eating only "
     "half.", 10, 8, 8, 9, 8),

    # Non-food objects / wrong contents
    ("At midnight I opened the fridge, found only baking soda, "
     "and briefly wondered whether my life needed deodorizing "
     "too.", 10, 9, 9, 9, 9),
    ("I opened the fridge at midnight and found batteries, nail "
     "polish, and no evidence that anyone here eats food.",
     10, 8, 9, 8, 8),
    ("The fridge at midnight holds one lemon, half an onion, and "
     "the ingredients for a meal I will never be brave enough "
     "to cook.", 9, 7, 7, 9, 7),
    ("At midnight I opened the fridge looking for dinner and "
     "found a science project wearing a yogurt lid.",
     10, 8, 10, 9, 8),

    # Standing-up calories / light as interrogation / party host
    ("The fridge at midnight has one rule: anything eaten "
     "standing in its light does not count until I sit down and "
     "remember it.", 10, 7, 7, 10, 7),
    ("I opened the fridge at midnight and the empty shelf stared "
     "back like I had shown up to a party I was supposed to "
     "cater.", 10, 9, 9, 8, 9),
    ("At midnight the fridge light hit me like an interrogation "
     "lamp, and I confessed to wanting the last dumpling.",
     10, 7, 9, 9, 6),
    ("Opening the fridge at midnight is the only time I read "
     "expiration dates like they are plot twists.",
     10, 8, 10, 9, 8),
    ("At midnight I opened the fridge three times in ten "
     "minutes, as if the contents were updating between visits.",
     10, 8, 9, 10, 7),
    ("I opened the fridge at midnight for one bite and woke up "
     "standing there holding an empty plate like it was evidence.",
     10, 8, 8, 9, 8),
    ("At midnight the fridge hums like it knows a secret, and "
     "the secret is that I am about to eat shredded cheese "
     "again.", 9, 7, 8, 9, 6),

    # --- Second-round additions (re-evaluation pass) ---------------
    # Fresh angles tested against the round-one leaders: fridge as
    # landlord / weather system / dating profile, food with a
    # forwarding address, the door as a slot machine, condiments
    # as a personality, and the apology / confession done without
    # the previous pickle-confession theme.
    ("At midnight I opened the fridge and the leftovers had left "
     "a forwarding address.", 10, 9, 10, 7, 9),
    ("Opening the fridge at midnight is pulling a slot machine "
     "lever that only ever pays out in mustard.",
     10, 8, 9, 8, 8),
    ("At midnight the fridge is less an appliance and more a "
     "landlord who only accepts rent in leftovers.",
     9, 8, 8, 7, 8),
    ("I opened the fridge at midnight and read its contents like "
     "a dating profile: mostly sauces, commitment issues.",
     10, 8, 8, 8, 8),
    ("At midnight I opened the fridge, found one egg, and "
     "briefly became a person with a plan for exactly one egg.",
     10, 8, 8, 9, 8),
    ("The fridge at midnight keeps my leftovers at a temperature "
     "best described as 'emotionally unavailable'.",
     9, 8, 8, 7, 8),
    ("At midnight I opened the fridge and thanked the ice tray, "
     "the only thing in there still making something.",
     10, 9, 9, 9, 9),
    ("I opened the fridge at midnight hoping the cake had "
     "multiplied, and it had, into crumbs.",
     10, 8, 10, 9, 8),
    ("At midnight I opened the fridge and the baking soda was "
     "still there, outlasting every plan I have ever made.",
     10, 8, 8, 9, 9),
]

# Stock phrases the judge penalises unless turned new.
STOCK_PHRASES = [
    "sad light", "snack raid", "diet", "midnight snack attack",
    "fridge light",  # allowed only with a genuinely new turn
    "guilty pleasure", "cheat meal", "willpower",
]

# Well-worn meme images (second-round addition): funny once,
# but in a field of thousands of entries they read as stock,
# so they carry a heavier penalty than the judge's named list.
MEME_PHRASES = [
    "shredded cheese", "raccoon", "goblin", "feral",
    "2 a.m.", "3 a.m.",  # scene says midnight; keep it exact
]

# Specific concrete objects beat generic "snack/food" wording in
# pairwise judging: one odd, true detail is what gets remembered.
SPECIFIC_OBJECTS = [
    "baking soda", "mustard", "ice tray", "egg", "dumpling",
    "grape", "yogurt", "ketchup", "batteries", "nail polish",
    "lemon", "onion", "cake", "cheese", "condiments",
]

# Deadpan social verbs aimed at fridge contents (apologized,
# thanked, negotiated...) signal the absurd-but-flat tone the
# emcee judge rewards, without explaining the joke.
DEADPAN_VERBS = [
    "apologized", "thanked", "negotiating", "respected",
    "confessed", "performed", "requested a lawyer",
]

# Judge-order weights: scene first, then surprise, economy,
# truth, freshness. Weights sum to 1.0.
WEIGHTS = {
    "scene": 0.30,
    "surprise": 0.30,
    "economy": 0.20,
    "truth": 0.10,
    "freshness": 0.10,
}


def sentence_count(text):
    """Count sentence-ending punctuation groups."""
    endings = re.findall(r"[.!?]+(?:\s|$)", text.strip() + " ")
    return len(endings)


def validate(line):
    """Return a list of validation problems (empty = valid)."""
    problems = []
    if not line or not line.strip():
        problems.append("empty line")
    if len(line) > MAX_CHARS:
        problems.append(f"too long: {len(line)} > {MAX_CHARS} chars")
    if sentence_count(line) != 1:
        problems.append(
            f"must be exactly one sentence, found {sentence_count(line)}")
    if "\n" in line.strip():
        problems.append("must be a single line")
    return problems


def length_bonus(line):
    """Small bonus for the punchy 80-150 char sweet spot."""
    n = len(line)
    if IDEAL_MIN <= n <= IDEAL_MAX:
        return 0.30
    if n < IDEAL_MIN:
        return 0.10
    return -0.20


def stock_penalty(line):
    """Penalise stock angles the judge named."""
    lowered = line.lower()
    penalty = 0.0
    for phrase in STOCK_PHRASES:
        if phrase in lowered:
            penalty += 0.35
    return penalty


def meme_penalty(line):
    """Heavier penalty for well-worn meme images (round two)."""
    lowered = line.lower()
    return 0.45 * sum(1 for p in MEME_PHRASES if p in lowered)


def specificity_bonus(line):
    """Reward one specific, true object over generic snack talk.

    Capped: a shopping list of objects stops being a joke, so
    only the first two specific objects earn anything.
    """
    lowered = line.lower()
    hits = sum(1 for obj in SPECIFIC_OBJECTS if obj in lowered)
    return 0.15 * min(hits, 2)


def deadpan_bonus(line):
    """Reward a flat social verb aimed at the fridge contents."""
    lowered = line.lower()
    return 0.20 if any(v in lowered for v in DEADPAN_VERBS) else 0.0


def explanation_penalty(line):
    """A line that needs explaining loses.

    'because', 'which means' and 'in other words' are the usual
    tells that the writer did not trust the twist to land.
    """
    lowered = line.lower()
    tells = ("because", "which means", "in other words", "basically")
    return 0.50 * sum(1 for t in tells if t in lowered)


def twist_bonus(line):
    """Reward a payoff that lands in the final words.

    Heuristic: the last clause after the final comma / 'and' /
    'like' / 'before' carries the twist, so a short, concrete
    ending clause scores better than a trailing explanation.
    """
    tail = re.split(r",| and | like | before | until ", line)[-1]
    words = tail.strip().strip(".").split()
    if 2 <= len(words) <= 8:
        return 0.25
    if len(words) == 1:
        return 0.10
    return 0.0


def score(candidate):
    line, scene, surprise, economy, truth, freshness = candidate
    base = (
        WEIGHTS["scene"] * scene
        + WEIGHTS["surprise"] * surprise
        + WEIGHTS["economy"] * economy
        + WEIGHTS["truth"] * truth
        + WEIGHTS["freshness"] * freshness
    )
    total = base + length_bonus(line) + twist_bonus(line)
    total += specificity_bonus(line) + deadpan_bonus(line)
    total -= stock_penalty(line) + meme_penalty(line)
    total -= explanation_penalty(line)
    if validate(line):
        total -= 5.0  # invalid lines can never win
    return round(total, 4)


def pairwise_margin():
    """Winner's score minus runner-up's: the pairwise gap.

    The final iteration should only ship when the winner is
    clearly ahead, so main() reports this margin in verbose
    mode and the pool was re-scored until it was decisive.
    """
    order = ranked()
    if len(order) < 2:
        return float("inf")
    return round(score(order[0]) - score(order[1]), 4)


def ranked():
    """All candidates, best first; deterministic tie-break."""
    return sorted(
        CANDIDATES,
        key=lambda c: (-score(c), len(c[0]), c[0]),
    )


def pick_winner():
    winner = ranked()[0][0]
    problems = validate(winner)
    if problems:
        raise ValueError(f"winner failed validation: {problems}")
    return winner


def write_entry(line):
    """Write to /output/entry.txt, fallback ./output/entry.txt."""
    for directory in ("/output", os.path.join(".", "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(line + "\n")
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")


def main(argv=None):
    verbose = "--verbose" in (argv or sys.argv[1:])
    if verbose:
        for rank, cand in enumerate(ranked(), start=1):
            print(f"{rank:2d}. {score(cand):.2f}  ({len(cand[0])} chars)"
                  f"  {cand[0]}")
        print(f"\nWinner margin over runner-up: {pairwise_margin():.2f}")
        print(f"Candidates evaluated: {len(CANDIDATES)}\n")
    winner = pick_winner()
    path = write_entry(winner)
    print(winner)
    print(f"({len(winner)} chars, 1 sentence, written to {path})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
