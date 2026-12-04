#!/usr/bin/env python3
"""The Headline From Crypto's Last Day — variant B: tabloid market-crash screamer.

Writes one newspaper headline (one line, 170 chars) to /output/entry.txt.
The headline is a loud tabloid front-page screamer about the final crash:
one absurd concrete scene (the last bitcoin sold for a pizza, Satoshi's
wallet moving after 17 years) and the twist that flips it (to pay a $47
parking fine; exchanges offering refunds in exposure).

Iteration trail (one concept, v5-v8, full 200-char budget):
  v5 (104c) "BITCOIN DEAD AT 17: LAST COIN SOLD FOR A PIZZA AS SATOSHI'S
    WALLET FINALLY MOVES — TO PAY A PARKING FINE" — single twist, too short.
  v6 (139c) "CRYPTO CRASHES TO ZERO: LAST BITCOIN SWAPPED FOR A PIZZA SLICE;
    SATOSHI'S WALLET MOVES FOR FIRST TIME IN 17 YEARS — TO PAY A PARKING
    TICKET" — "swapped for a slice" weaker than "sold for a pizza", fine
    has no price, no second punch.
  v7 (135c) "CRYPTO DIES AT 17: LAST BITCOIN TRADED FOR A PIZZA AS SATOSHI'S
    WALLET MOVES FOR THE FIRST TIME IN 17 YEARS — TO PAY A $47 PARKING FINE"
    — sharp and specific, but leaves 65 chars of budget unused.
  v8 (170c, chosen) = v7 + "; EXCHANGES OFFER REFUNDS IN EXPOSURE" — second
    absurd concrete detail keeps the tabloid-screamer energy and fills the
    budget; present-tense "DIES" is classic headline voice.
"""

import os

ENTRY = (
    "CRYPTO DIES AT 17: LAST BITCOIN SOLD FOR A PIZZA AS SATOSHI'S WALLET "
    "MOVES FOR THE FIRST TIME IN 17 YEARS \u2014 TO PAY A $47 PARKING FINE; "
    "EXCHANGES OFFER REFUNDS IN EXPOSURE"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Copy to the repo root for convenience; the grader sandbox mounts the
    # repo read-only, so this must never crash the run.
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
