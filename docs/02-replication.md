# 02 — Replication and discovery history

A rule fitted to fourteen cells and confirmed on two is only compelling if the
rule was not *chosen* after trying many alternatives. This page records the
whole search path, the formulas that were rejected, and one convention that was
genuinely post hoc.

## The honest headline

**The search was short and the conventions were nearly all fixed in advance —
with one exception, stated plainly:**

> The rule derived from the fourteen prime cells was `3301 − p(index(k))`.
> That predicts **−1206** and **−4516** for the two held-out cells.
> The grid holds **1206** and **4516**.
> **The absolute value was added after seeing this.**

So the accurate claim is: *the rule predicted both held-out magnitudes exactly,
with the prime selection and index recurrence entirely fixed beforehand; the
sign convention is post hoc.*

The weaker claim is still very strong — two independent four-digit magnitudes
hit exactly, and the amendment is a single bit of freedom, not a free parameter
— but "the rule predicted both held-out cells" overstates it, and we do not
make that claim.

## Search path, in order

| # | what was tried | outcome |
|---|---|---|
| 1 | Row and column sums, testing the community magic-square claim | **rejected** — 12670, 12713, 12350, 8250; nothing makes 3301 or 1033 |
| 2 | "The values are indices into the rune stream" (all 16 are < 12,956) | hypothesised here, **tested later in [06](06-grid-as-key.md), null** |
| 3 | **3301 − v** — the first arithmetic transform tried | 14 of 16 prime → pursued |
| 4 | Prime indices of those 14 | → 1, 2, 3, 4, 6, 9, 14, 22, 35, 56, 90, 145, 234, 378 |
| 5 | First differences of the indices | **observed** to be Fibonacci; not searched for |
| 6 | Plotting cells by sequence rank | **observed** to be a spiral; not searched for |
| 7 | Extending the rule to ranks 15 and 16 | magnitudes exact; sign amended |

Steps 5 and 6 are the ones that matter for this question, and in both the
pattern was read off the output rather than hunted for. No alternative
difference rule or layout was tried, because the first thing computed was
already the answer.

### Why `3301 − v` was the first thing tried

Not a free choice. 3301 is the group's own number, and the grid prints **3299 in
red** — two below 3301, and the only coloured numeral on the page. The page is
pointing at the subtraction.

## Formulas considered and rejected

Checked by hand against the prime list during step 4–5, before the Fibonacci
structure was noticed:

| candidate recurrence | fails at |
|---|---|
| `a(n+1) = nextprime(2·a(n))` | 2 → 5, but the sequence needs 3 |
| `a(n+1) = largest prime < 2·a(n)` | holds to 43, then gives 83 where the grid needs 79 |
| `a(n+1) = nextprime(2·a(n) − 1)` | 5 → 11, needs 7 |
| `a(n) = a(n−1) + a(n−2) + a(n−3)` | holds to 79, then gives 145 where the grid needs 149 |

Tried afterwards, and null:

| candidate | outcome |
|---|---|
| 3301's own prime index (464) appearing in the sequence | the sequence steps 378 → 611, skipping it |
| the sequence continuing into the book (term 17 = 10,176, term 18 = 19,866) | overruns the 12,956-rune book immediately |
| the 16 values, indices or primes as positions in the rune stream | 10 readings, all gibberish — [06](06-grid-as-key.md) |
| the sequence as a cipher key | 60 registered configurations, all null — [06](06-grid-as-key.md) |

## How to reject this result

Three ways, and we would want to hear about any of them:

1. **Prior art.** If the construction is already documented anywhere, the
   novelty claim fails. The ledger search found nothing, but one repository is
   not the field.
2. **Transcription error.** The whole thing rests on sixteen four-digit numbers
   read from a JPEG. `data/p15_grid.txt` records them; the source is
   `LiberPrayground/pages/p15-22.txt`. If any digit is wrong, re-run
   `src/verify_p15_grid.py` and it will fail loudly.
3. **The chance argument.** Fourteen of sixteen values yielding primes under a
   motivated transform, whose indices then differ by Fibonacci, and whose ranks
   then form a spiral, with two held-out magnitudes exact — we take the joint
   probability to be negligible, but we have not computed a formal null and do
   not claim one.

## What an independent replication should do

- Re-read the sixteen numbers from the page image, independently of our
  transcription.
- Implement the rule from [03 — Indexing](03-indexing.md) without looking at our
  code, and check it reproduces all sixteen cells.
- Confirm the sign caveat above is reflected in whatever is published.
