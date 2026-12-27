# 00 — Correction: the page-15 construction was not ours

**Posted 2026-12-27, the same day as the original claim.**

An earlier version of this repository presented the page-15 grid construction as
a new result. **It is not. It was published in 2016, and the claim was wrong.**

## The prior art

**[1] mortlach, "The Fibonacci-Prime-Spiral & Zeckendorf's Theorem",
Calypne forum, 27 September 2016.** Opens: *"a way to exactly reproduce the
number square on Page 15."* Gives the primes to 7817, the Fibonacci sequence to
987, and states that **7817 is the 988th prime** — the same terminal index this
repository reported. The title alone names two of the three components.

**[2] `runeslatin.pdf`, a solver working file, 2016.** Contains the grid, the
row and column sums, and then, in order: *"make 4516 and 1206 negative"*,
*"subtract from 3301"*, the full prime list including 4507 and 7817,
*"all primes"*, and *"order of the numbers if 2 is 0"*.

Between them these cover **every element** this repository claimed: the
subtraction from 3301, the prime indexing, the Fibonacci stepping, the spiral
ordering, the terminal index 988, and the sign treatment of the final two
cells.

## How the error happened

The novelty claim rested on grepping **one** archive — the RiskAverse ledger —
which mentions the grid only to set it aside. Both sources above were in this
project's own `refs/` directory on disk the entire time and were never
searched. The claim "appears new" was published on that basis.

The sign amendment makes it sharper. This repository reported the absolute
value as a post-hoc amendment of its own. Source [2] had already written
*"make 4516 and 1206 negative"* in 2016 — the same observation, a decade
earlier.

## The second correction: there was no held-out test

The earlier text described cells 15 and 16 as held out and then predicted. They
were not held out. **All sixteen values were read off the page at the start.**
The two were set aside because they failed the prime test, and the target
magnitudes were known while the sign convention was being chosen. Seen, then
set aside, is not a holdout, and "predicted" was the wrong word for it.

The construction also fixes from the first six cells once both starting values
are given, so fourteen cells was never the minimum the derivation needed.

## What this leaves

The construction is correct and the verification script is sound — all sixteen
cells do regenerate exactly. What is withdrawn is **authorship and novelty**,
and the claim of a predictive test.

### Fourth correction: the outguess finding is prior art too

A full index of the corpus (5,245 files) found it immediately. The 2014 solvers
hit the same 58,152-byte outguess outputs during the original solve, XORed them,
measured their entropy, and filed the result under a name that states the
conclusion: **"Final result of XOR started last night; images and MP3 - outguss
noise.txt"**. This repository measured the same thing on the Liber Primus page
set and quantified it. **A refinement of a 2014 conclusion, not a discovery.**

**That leaves one result: the cross-page nulls** — and the only thing supporting
their originality is that no prior art was found, which this page has
established is a weak guarantee.

**A third claim fell in the same sweep.** The 60-configuration rejection of the
grid as a cipher key is also a reconfirmation:
`refs/cicada3301/tools/solvers/jbo-tools/transformers.py` already implements
`Page15FuncPrimesTransformer` (*"abs(3301 - p) … derived from Page 15's square
matrix, which works on primes indexed by the Fibonacci sequence"*),
`Page15FiboPrimesTransformer` and `SpiralSquareKeystreamTransformer`, and
`experiments.py::page15_function_keystream` runs them across every unsolved
section with more variants than mine.
**Pages 49–51 are not ours** — the 2014 release shipped its own `.dec` files,
so the representation was already known; this repository only re-derived the
encoding rule and checked it.

## The lesson, kept on the record

Search every archive on disk before claiming novelty, and do not publish a
novelty claim built on one source. Three separate claims here were overturned by
reading files that were already on the same disk — including working code that
implements the exact thing being claimed. A verified construction and an original
construction are different things, and only the first was ever established
here.
