# 03 — Indexing conventions, pinned

The formula is worthless if a reader can land on an off-by-one variant. This
page fixes every convention explicitly and proves the choice is forced.

## The simple statement

> **Prime order is 0-based (P0 = 2), and the orders are the distinct Fibonacci
> numbers: 0, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987.**
> `cell = |3301 − P(order)|`, placed along the spiral.

That is the whole construction, and it is how the 2016 archive states it
(`NUMBER SQUARE.docx`). The two-seed recurrence documented below is an
**equivalent but needlessly complicated** form: its awkward "two seeds" are an
artefact of the standard Fibonacci sequence containing **1 twice**. Take the
duplicate once and the recurrence disappears.

An earlier version of this page presented the two-seed form as the rule, and an
independent replication flagged it as "incomplete as stated". Both readings were
chasing the duplicated 1. `src/verify_p15_grid.py` now computes both and asserts
they agree.

## Definitions

**Prime numbering.** `p(1) = 2`, `p(2) = 3`, `p(3) = 5`, … — **1-based**, so
`p(k)` is the k-th prime. (If you prefer 0-based, use `p(0) = 2` and shift every
index below down by one; the sweep below shows the two are equivalent and that
nothing else is.)

**Fibonacci.** `F(1) = 1`, `F(2) = 1`, `F(3) = 2`, `F(4) = 3`, `F(5) = 5`, … —
the standard sequence with **two leading ones**. (The duplicate is exactly what
makes the recurrence below need two seeds; see the simple statement above.)

**The recurrence index** — call it `k` — runs 1…16 and selects which prime.

```
index(1) = 1
index(2) = 2
index(k+1) = index(k) + F(k-1)        for k >= 2
```

So the step applied between index(2) and index(3) is `F(1) = 1`, between
index(3) and index(4) is `F(2) = 1`, between index(4) and index(5) is
`F(3) = 2`, and so on. **The first difference in the observed list is therefore
1, 1, 1, 2, 3, 5, …** — three leading ones, not two, because index(1)→index(2)
is a step of 1 that is *not* a Fibonacci term.

That is the single easiest thing to get wrong, so it is stated twice.

**The grid traversal index** — also 1…16, and **deliberately the same numbers**,
but a different thing. It is the position along the spiral, not a position in
the recurrence. Cell at spiral step `k` holds the value built from `index(k)`.
They coincide by construction; they are not the same quantity, and a
reimplementation should keep them in separate variables.

## The resulting sequences

| k | index(k) | p(index(k)) | 3301 − p | cell = \|3301 − p\| |
|---|---|---|---|---|
| 1 | 1 | 2 | 3299 | 3299 |
| 2 | 2 | 3 | 3298 | 3298 |
| 3 | 3 | 5 | 3296 | 3296 |
| 4 | 4 | 7 | 3294 | 3294 |
| 5 | 6 | 13 | 3288 | 3288 |
| 6 | 9 | 23 | 3278 | 3278 |
| 7 | 14 | 43 | 3258 | 3258 |
| 8 | 22 | 79 | 3222 | 3222 |
| 9 | 35 | 149 | 3152 | 3152 |
| 10 | 56 | 263 | 3038 | 3038 |
| 11 | 90 | 463 | 2838 | 2838 |
| 12 | 145 | 829 | 2472 | 2472 |
| 13 | 234 | 1481 | 1820 | 1820 |
| 14 | 378 | 2593 | 708 | 708 |
| 15 | 611 | 4507 | **−1206** | **1206** |
| 16 | 988 | 7817 | **−4516** | **4516** |

## The spiral

Outward from the centre of the 4×4. In (row, column), 0-based:

```
(1,1) (1,2) (2,2) (2,1) (2,0) (1,0) (0,0) (0,1) (0,2) (0,3) (1,3) (2,3) (3,3) (3,2) (3,1) (3,0)
```

which places the spiral step numbers as

```
 7   8   9  10
 6   1   2  11
 5   4   3  12
16  15  14  13
```

## Proof that the convention is forced

`src/verify_indexing.py` sweeps the first two indices, three Fibonacci seed
pairs and both prime-numbering bases — 24 combinations:

```
matching conventions: [(0, 1, (1, 1), 0), (1, 2, (1, 1), 1)]
Both are the same convention, written 0-based and 1-based.
Every other seed or offset fails, so the convention is pinned.
```

Two matches, and they are one convention expressed twice. **No other variant
reproduces the grid**, so a reimplementation either matches exactly or is
visibly wrong on the first cell.
