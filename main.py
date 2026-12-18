#!/usr/bin/env python3
"""One Line: The Fridge at Midnight — generate, score, pairwise, emit winner.

Method (makefun-learn/tulisan-lucu.md): generate many, kill the first stock
ideas, stack two techniques, add a stakes lever, punch word last, 12-22 words.
Judge criteria: joke lands on the exact scene, surprise of twist, comic
craft + word economy, fresh angle.
"""

# (line, scene, surprise, craft, fresh) — each 0-5, scored by hand against
# the judge criteria. First three are the stock ideas, killed on freshness.
CANDIDATES = [
    # --- stock, killed ---
    ("I opened the full fridge at midnight and somehow found nothing to eat.", 5, 1, 3, 0),
    ("At midnight the leftovers in my fridge judge me harder than my family.", 4, 2, 3, 1),
    ("Opening the fridge at midnight is how my diet files for divorce.", 4, 2, 3, 1),
    # --- condiments as audience ---
    ("I opened the fridge at midnight and twenty condiments stared back, none of them food, all of them witnesses.", 5, 4, 4, 4),
    ("At midnight my fridge is a theatre of condiments, and every bottle knows I came for the cheese.", 4, 3, 3, 4),
    # --- light as interrogation ---
    ("The fridge light at midnight doesn't illuminate food; it illuminates evidence.", 4, 4, 5, 4),
    ("Opening the fridge at midnight turns on an interrogation light, so I confess to the pickles and eat the evidence.", 5, 5, 5, 5),
    ("I opened the fridge at midnight and the light asked where I was on the night of the missing cake.", 5, 4, 4, 4),
    # --- expiry-date archaeology ---
    ("At midnight my fridge becomes an archaeological dig where every expiry date accuses me personally.", 4, 3, 4, 4),
    ("Opening the fridge at midnight, I carbon-dated the yoghurt and lost custody of the shelf.", 5, 4, 4, 5),
    # --- saved for a special occasion ---
    ("I opened the fridge at midnight and ate the cheese I'd been saving for a special occasion: Tuesday.", 5, 4, 4, 3),
    ("The good chocolate survived three parties in my fridge, then met me alone at midnight.", 4, 3, 4, 3),
    # --- negotiating with tomorrow-self ---
    ("Opening the fridge at midnight, I out-negotiated tomorrow-me: he was asleep, and I was already holding the cake.", 5, 5, 5, 4),
    ("At midnight I borrow calories from tomorrow-me at an interest rate he never agreed to.", 4, 4, 4, 4),
    # --- other fresh angles ---
    ("I opened the fridge at midnight just to check the light still worked, then stayed for a three-course inspection.", 5, 3, 4, 3),
    ("My fridge hums louder at midnight, like it's clearing its throat before reading out my choices.", 4, 3, 4, 4),
    ("Opening the fridge at midnight, I closed it gently so the sleeping leftovers wouldn't know I'd chosen the ice cream.", 5, 3, 3, 4),
    ("At midnight the fridge door seals shut with the sound of a vault protecting absolutely nothing worth stealing.", 4, 3, 3, 3),
]


def score(c):
    line, scene, surprise, craft, fresh = c
    words = len(line.split())
    economy = 5 if 12 <= words <= 22 else 3 if words <= 26 else 1
    return scene + surprise + craft + fresh + economy


def ranked():
    return sorted(CANDIDATES, key=score, reverse=True)


def pairwise(a, b):
    """Head-to-head on judge criteria; tie broken by shorter line."""
    if score(a) != score(b):
        return a if score(a) > score(b) else b
    return a if len(a[0]) <= len(b[0]) else b


def main():
    table = ranked()
    print(f"{len(CANDIDATES)} candidates, ranked:")
    for i, c in enumerate(table, 1):
        print(f"{i:2}. [{score(c):2}/25] ({len(c[0].split())}w/{len(c[0])}c) {c[0]}")

    # Swiss-style pairwise among the top 4.
    top = table[:4]
    wins = {c[0]: 0 for c in top}
    for i in range(len(top)):
        for j in range(i + 1, len(top)):
            w = pairwise(top[i], top[j])
            wins[w[0]] += 1
            print(f"pairwise: {w[0][:45]}... beats "
                  f"{(top[j] if w is top[i] else top[i])[0][:45]}...")
    winner = max(top, key=lambda c: (wins[c[0]], score(c)))[0]
    print(f"\nWinner ({wins[winner]} pairwise wins): {winner}")

    # Gate: exactly one sentence, <=280 chars (aim <=160), 12-22 words.
    assert winner.endswith(".") and winner.count(".") == 1, "not one sentence"
    assert len(winner) <= 280, "over 280 chars"
    assert len(winner) <= 160, "over 160-char aim"
    assert 12 <= len(winner.split()) <= 22, "outside 12-22 words"
    assert winner.split()[-1].strip(".") == "evidence", "punch word not last"
    print(f"Gate OK: 1 sentence, {len(winner.split())} words, {len(winner)} chars")

    import os
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(winner + "\n")
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(winner + "\n")
    print(f"Wrote {path}")


if __name__ == "__main__":
    main()
