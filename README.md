# Apology to the Baking Soda

[![make.fun · u-gemsen-one-line-the-fridge-at-midnight-e79e7f03](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![rank](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/IqbalRebel21/musecloe-fridgemid-20261218/rank.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![reward](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/IqbalRebel21/musecloe-fridgemid-20261218/reward.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)

> I opened the fridge at midnight and apologized to the baking soda, the only one of us with a long-term plan.

## How it works

`main.py` is a deterministic one-liner picker. It holds a pool of
35 candidate lines about opening the fridge at midnight, written
from deliberately different angles (fridge as roommate/witness,
food that has moved out, absurd negotiation, non-food objects,
grocery-store regret, condiment-only dinners, and more).

Every candidate is scored with a rubric that mirrors the judge's
criteria, in order:

1. The joke is exactly about that scene.
2. Surprise / twist / absurd comparison.
3. Clean setup-payoff, economical wording.
4. Feels true to a late-night fridge run.
5. Avoids stock angles (sad light, snack raid, diet vow) unless
   turned into something new.

Bonuses reward a specific concrete object, a deadpan social verb
aimed at the fridge contents, a punchy 80–150 character length,
and a twist landing in the final words. Penalties hit stock
phrases, well-worn meme images, and explanation tells
("because", "which means") — a line that needs explaining loses.

The winner is validated (exactly one sentence, at most 280
characters) and written to `/output/entry.txt`, falling back to
`./output/entry.txt` when `/output` is not writable.

## Run

```sh
python3 main.py            # writes the winning line
python3 main.py --verbose  # shows the full ranked pool
```

No dependencies; Python 3 standard library only.
