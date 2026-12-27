# 07 — Prior work

Nearly everything this repository rests on was done by other people. Keeping the
credit straight is also what keeps the ledger honest.

## Solved by the community, 2014

Nine sections of the Liber Primus, with their keys:

| page | key / method |
|---|---|
| warning, wisdom, loss of divinity, jpg229, p57 parable | plaintext (Atbash/shift already applied in transcription) |
| welcome | Vigenère, key `DIVINITY`, with ᚠ interrupts |
| koan 1 | Atbash then Vigenère, key `Y` |
| jpg107–167 | Vigenère, key `FIRFUMFERENFE` |
| p56 "an end" | prime-shift, `(rune − prime + 1) % 29` |

Cicada published the page-56 decoder themselves in the 2014 release
(`puzzles/2014/assets/stage11/56.py`).

## The transcriptions

- [LiberPrayground](https://github.com/relikd/LiberPrayground) — the canonical
  rune transcriptions, dictionaries and n-gram data this work uses throughout.
- [cicada3301 archive](https://github.com/krisyotam/cicada3301) — a second
  transcription, the page images, and the 2014 release artifacts.
- The scream314 and cijhho archives, mirrored within the above.

## The page-15 grid construction

**mortlach**, "The Fibonacci-Prime-Spiral & Zeckendorf's Theorem", Calypne
forum, 27 September 2016 — *"a way to exactly reproduce the number square on
Page 15"*, with the primes to 7817, the Fibonacci sequence to 987, and the note
that 7817 is the 988th prime.

**`runeslatin.pdf`**, a 2016 solver working file — the grid, its row and column
sums, *"make 4516 and 1206 negative"*, *"subtract from 3301"*, the prime list,
and *"order of the numbers if 2 is 0"*.

This repository initially claimed that construction as new. It was not. See
[00 — Correction](00-correction.md).

## The pre-registered ledger

[RiskAverse Technology](https://www.riskaversetechnology.company/work/liber-primus)
— **1.24 billion decoder tests, 76 lanes, 46 closed null**, all pre-registered.
Established, among much else:

- the **key-skip rule** (a repeat-avoiding feedback stage, q_fire ≈ 0.81);
- the **three stream laws** — the adjacent-repeat deficit and two within-word
  echoes at lags 5 and 6;
- the **ᚠ interrupt convention** on the solved pages;
- the **word-length fingerprint** — the unsolved pages' word lengths are not
  English prose (χ² 183, p 0.0005, against the book's own English at p 0.60);
- that **page boundaries are typographic**, not cipher resets, and the
  line-initial effect is a proportional-font artifact.

Their negative results are as valuable as any positive one, and this repository
does not re-run lanes they closed.

## What is ours

Only three things, and stated cautiously: the steganography audit's
identification of the 58,152-byte blobs as tool noise, the 60-configuration
rejection of the grid as a cipher key, and the cross-page nulls. Everything else
in this repository is inherited — including the grid construction, the
magic-square sums, and the pages 49–51 representation.
