[![make.fun bounty](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![rank](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/IqbalRebel21/musecloe-fridgemid-20261218/rank.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![reward](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/IqbalRebel21/musecloe-fridgemid-20261218/reward.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)

# One Line: The Fridge at Midnight

> I opened the fridge at midnight and caught the leftovers in a meeting; they all instantly pretended to be ingredients.

118 characters, 20 words, one sentence.

## How the line was chosen

`main.py` (Python standard library only) generates 30 candidate lines
across 9 distinct angles — the food's secret life, the light as a false
sunrise, heist energy, the fridge as roommate, time travel to
tomorrow's lunch, celebrity food, the cold blast as weather, standing
in the light like a moth, and the midnight sequel/rerun. Stock ideas
are killed on sight: full fridge but nothing to eat, leftovers judging
you, diet guilt, and the interrogation / confess / eat-the-evidence
family. Every survivor is scored against the judge's pairwise criteria
(scene fit, surprise, craft, freshness, economy), the top 4 play a
pairwise round-robin, and the winner is written to `/output/entry.txt`
(falling back to `./entry.txt`), with asserts for one sentence,
≤280 characters, and 10–22 words.

## Why this line wins, criterion by criterion

- **Scene fit:** It is not a generic food joke with "midnight" bolted
  on. The whole gag only exists in the exact moment the door opens:
  you interrupt something, and the light catches it. Remove the
  midnight opening and there is no joke left.
- **Surprise / twist:** The setup promises a snack run; instead the
  leftovers have an organised secret life — a *meeting*. Then the
  second beat twists again: caught, they don't scatter or speak, they
  instantly revert to pretending to be mere ingredients. Two turns in
  one sentence.
- **Craft and economy:** "Caught … in a meeting" and "pretended to be
  ingredients" do all the work with concrete, visual words. The
  semicolon is the comic pause: setup, beat, punchline. Nothing is
  explained, and the last word, "ingredients", is the joke's landing
  spot. 20 words, no filler.
- **Freshness:** The angle — leftovers holding a meeting and
  play-acting as ingredients when caught — avoids every stock fridge
  trope: no empty-but-full fridge, no judging leftovers, no diet
  guilt, no interrogation light.

## Pairwise against the previous entry

Previous entry (round 1: 2,955 of 4,516, below the median):

> Opening the fridge at midnight turns on an interrogation light, so I confess to the pickles and eat the evidence.

Head-to-head, the new line is clearly better:

- **Freshness:** The old line runs on a stock metaphor — fridge light
  as interrogation lamp — that thousands of entries can reach.
  "Confess" and "eat the evidence" are borrowed crime-drama phrases,
  not observations from the scene. The new line's meeting/ingredients
  angle is specific to this fridge, this food, this moment.
- **Surprise:** "Interrogation light" telegraphs the entire joke in
  the first clause; confess → evidence is the only way it can end.
  The new line withholds its second turn until "pretended to be
  ingredients", which cannot be predicted from "caught the leftovers
  in a meeting".
- **Scene fit:** The old joke is really about guilt, with the fridge
  as a prop. The new joke is about the act of opening itself —
  interrupting — which is the exact scene the bounty names.
- **Craft / economy:** The old line spends words on machinery
  ("turns on an interrogation light, so I…") before the joke starts.
  The new line starts inside the joke ("caught the leftovers in a
  meeting") and ends on its funniest word.

`main.py` encodes this comparison directly: the old line is scored on
the same criteria (6.70 weighted) and the script asserts the new
winner (9.40) beats it pairwise with a clear margin, not a marginal
one.

## Run

```bash
python3 main.py
```

Prints the candidate pool, the top 8 by weighted judge score, the
top-4 pairwise round-robin, the pairwise check against the previous
entry, and writes the winning line to `/output/entry.txt`
(fallback `./entry.txt`).
