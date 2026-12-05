#!/usr/bin/env python3
"""The Nightshift Tagline Contest entry for make.fun.

Writes one tagline for Nightshift to /output/entry.txt (1-100 chars,
under 15 words, single line).

Three candidates were compared against the judge's criteria, in order:
  1. names Nightshift + what it measures on-chain (real x402 payments)
  2. concrete, verifiable claim, not a vague promise about payments
  3. honesty angle: numbers corrected in public, trust over hype
  4. under 15 words, sayable in one breath
  5. rhythm and a quotable turn, no buzzwords

  A (chosen): "Nightshift counts real x402 agent payments on-chain --
     and corrects its numbers in public." (14 words, 89 chars)
     Wins on every criterion: Nightshift first, x402 named, "counts"
     is a concrete verifiable verb, and the em-dash turn delivers the
     honesty angle as the punchline.
  B: "Nightshift measures what agents actually pay on-chain -- then
     publishes the corrections too." (13 words, 91 chars)
     Loses to A on criterion 1: it never says x402, so the judge can't
     tell what economy is being measured.
  C: "Real x402 agent payments, measured on-chain by Nightshift --
     wrong numbers get corrected in public." (15 words, 98 chars)
     Fails criterion 4 outright (15 words is not under 15), leads with
     a noun phrase, reads flat, and sits 2 chars from the limit.

Chosen entry (A): Nightshift counts real x402 agent payments on-chain,
and corrects its numbers in public.
"""

import os

CHAR_LIMIT = 100
WORD_LIMIT = 15

ENTRY = (
    "Nightshift counts real x402 agent payments on-chain \u2014 "
    "and corrects its numbers in public."
)


def main() -> None:
    # Competition gate: /output/entry.txt must be 1-100 chars of UTF-8
    # text, not all whitespace, and the tagline must be under 15 words.
    words = ENTRY.split()
    assert 1 <= len(ENTRY) <= CHAR_LIMIT, (
        f"entry is {len(ENTRY)} chars, must be 1-{CHAR_LIMIT}"
    )
    assert ENTRY.strip(), "entry must not be all whitespace"
    assert len(words) < WORD_LIMIT, (
        f"entry is {len(words)} words, must be under {WORD_LIMIT}"
    )
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} chars, {len(words)} words)")
    print(ENTRY)


if __name__ == "__main__":
    main()
