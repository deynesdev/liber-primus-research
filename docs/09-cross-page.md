# 09 — Do the construction's components recur elsewhere?

**Status: four tests, four nulls.**

Registered before running. The page-15 construction has four components —
distance from 3301, prime indexing, Fibonacci stepping, and a centre-out spiral.
A full visual inventory of all 56 unsolved pages found numerals in exactly two
places: the grid itself, and **pages 49–51**. So that is the only place in the
book where the components could recur in numeric form, and it is where these
tests look.

Spiral *ornament* — the curled plant motifs on p40–p48 and p55 — is decoration,
not a reading order. Testing iconographic resemblance would be pattern-matching,
so it was excluded by design rather than overlooked.

Controls: 200 random 256-byte blocks, seed 3301, bands at roughly the 2.5th and
97.5th percentiles.

## T1 — spiral layout

The grid is 4×4 read centre-out, and in that order its values are monotone in
the underlying sequence. Pages 49–51 give **256 = 16²** bytes. If the same
design governed both, a centre-out spiral over a 16×16 square should expose
ordering that reading order does not.

| reading | statistic | observed | control [band] |
|---|---|---|---|
| reading order | longest non-decreasing run | 5 | 5.2 [4…7] |
| **spiral** | longest non-decreasing run | **6** | 5.2 [4…7] |
| reading order | mean \|lag-1 diff\| | 85.09 | 85.72 [77.69…92.87] |
| **spiral** | mean \|lag-1 diff\| | **85.52** | 85.64 [78.10…93.05] |

Spiral order is no more ordered than reading order, and both sit inside the
band. **The 16 → 256 relation is a coincidence of squares.** Null.

## T2 — bytes as prime indices

Fibonacci terms among the gaps of `p(b)`: observed **4**, control 2.2 [0…5].
Null.

## T3 — distance from 3301

Same test over `|3301 − p(b)|`: observed **4**, control 2.2 [0…5]. Null.

## T4 — direct reuse

| set | present as bytes | chance | 16-bit LE | BE |
|---|---|---|---|---|
| indices | 7 of 13 | 8.2 | 0 | 0 |
| primes | 3 of 9 | 5.7 | 0 | 0 |

Both byte counts are **below** chance; no 16-bit occurrence in either
endianness. Null.

## What this does and does not say

It says the components do not demonstrably recur in pages 49–51.

It does **not** say the construction is isolated by design. Those bytes behave
like uniform random data under every statistic applied to them, so a test
against them **has little power to detect any structure at all**. A null here is
weak evidence. It shows that the one well-motivated comparison available found
nothing — not that nothing is there.

## Not retried

Fibonacci-cumulative positions as indices into the rune stream (tested, null),
Fibonacci and Lucas keystreams (closed null at any start in the prior record),
generic prime streams (closed null).
