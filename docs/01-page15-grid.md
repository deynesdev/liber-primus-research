# 01 — The page-15 number grid

> **Not our discovery.** This construction was published in 2016; see
> [00 — Correction](00-correction.md). This page documents it, with our
> verification script. It does not claim it.
>
> **A third prior-art source has since turned up**, `NUMBER SQUARE.docx` in the
> 2016 archive, and it states the rule more simply than we did: prime order is
> 0-based and the orders are the **distinct Fibonacci numbers**. See
> [03 — Indexing](03-indexing.md).

Page 15 of the unsolved Liber Primus (image `32.jpg`) carries, under a red runic
heading, sixteen four-digit numbers in a 4×4 block. **3299 is printed in red**;
every other numeral is black. It is the only structured array of arabic numerals
in the book.

```
3258  3222  3152  3038
3278  3299  3298  2838
3288  3294  3296  2472
4516  1206   708  1820
```

## The rule

> **cell(k) = |3301 − p(index(k))|**, placed at step *k* of an outward spiral
> from the centre of the 4×4, where
> **index(1) = 1, index(2) = 2, index(k+1) = index(k) + F(k−1)**.

Conventions are pinned in [03 — Indexing](03-indexing.md), including a sweep
showing no other off-by-one variant reproduces the grid.

## How it reads out

**Step 1 — subtract from 3301.** Fourteen of the sixteen differences are prime:

```
2, 3, 5, 7, 13, 23, 43, 79, 149, 263, 463, 829, 1481, 2593
```

**Step 2 — take their prime indices.**

```
1, 2, 3, 4, 6, 9, 14, 22, 35, 56, 90, 145, 234, 378
```

The consecutive differences are **1, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144**
— Fibonacci, after one leading step of 1 that is not a Fibonacci term.

**Step 3 — plot each cell by its rank in that sequence.**

```
 7   8   9  10
 6   1   2  11
 5   4   3  12
 ·   ·  14  13
```

A clean outward spiral from the centre. The two cells that failed step 1 sit
exactly where ranks 15 and 16 belong.

**Step 4 — extend the rule.** index(15) = 378 + 233 = 611 and
index(16) = 611 + 377 = 988.

| | predicted | grid holds |
|---|---|---|
| p(611) = 4507 | \|3301 − 4507\| = **1206** | **1206** |
| p(988) = 7817 | \|3301 − 7817\| = **4516** | **4516** |

Both magnitudes exact — but **this was not a prediction**. All sixteen values
were read off the page before any of this began; these two were set aside
because they failed step 1, and their magnitudes were known while the sign
convention was being chosen. The 2016 solver file had already written *"make
4516 and 1206 negative"*. See [00 — Correction](00-correction.md).

## Verification

```bash
$ python3 src/verify_p15_grid.py
prime indices : [1, 2, 3, 4, 6, 9, 14, 22, 35, 56, 90, 145, 234, 378, 611, 988]
primes        : [2, 3, 5, 7, 13, 23, 43, 79, 149, 263, 463, 829, 1481, 2593, 4507, 7817]

regenerated          transcription        match
  [3258, 3222, 3152, 3038] [3258, 3222, 3152, 3038] True
  [3278, 3299, 3298, 2838] [3278, 3299, 3298, 2838] True
  [3288, 3294, 3296, 2472] [3288, 3294, 3296, 2472] True
  [4516, 1206, 708, 1820]  [4516, 1206, 708, 1820]  True

ALL 16 CELLS REGENERATED EXACTLY: True
```

The script reads the grid out of the transcription rather than trusting a
hard-coded copy, and compares cell by cell.

## It is not a magic square

| | sum |
|---|---|
| rows | 12670, 12713, 12350, 8250 |
| columns | 14340, 11021, 10454, 10168 |

Nothing sums to 3301 or to 1033. **The magic-square reading of this grid is
unsupported** and should be retired. The construction is arithmetic, not
additive-magic.

## What it does not do

It does not decrypt page 15, or any page. See
[06 — Grid as a key](06-grid-as-key.md).

## Status against the prior record

**Published in 2016 — this is not a new result.**

- mortlach, "The Fibonacci-Prime-Spiral & Zeckendorf's Theorem", 27 September
  2016: *"a way to exactly reproduce the number square on Page 15"*, with the
  primes to 7817 and the note that 7817 is the 988th prime.
- `runeslatin.pdf`, 2016: the grid, the row and column sums, *"make 4516 and
  1206 negative"*, *"subtract from 3301"*, the prime list, and *"order of the
  numbers if 2 is 0"*.

The RiskAverse ledger mentions the grid only to set it aside (*"a numeral, not
runes"*), and searching that ledger alone is how this repository came to claim
novelty it did not have. Both sources above were on disk here the entire time.
