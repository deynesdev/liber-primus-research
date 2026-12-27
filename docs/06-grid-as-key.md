# 06 — The grid as a cipher key: rejected

> **Also prior work.** `jbo-tools/transformers.py` in this field's archive
> already implements this as `Page15FuncPrimesTransformer`,
> `Page15FiboPrimesTransformer` and `SpiralSquareKeystreamTransformer`, run over
> every unsolved section. What follows is a narrower reconfirmation.
> See [00 — Correction](00-correction.md).

**Status: rejected.** The construction is real; it is not a cipher key.

The hypothesis was reasonable and was registered before testing: the grid is
*on* page 15, it generates a sequence rather than fitting one, and Cicada
demonstrably enciphered page 56 with a prime-shift keystream — their own
decoder is published (`stage11/56.py`, 2014): `(rune − prime + 1) % 29`.

## A structural objection, recorded before the test

`index(k)` grows like Fibonacci: index(40) ≈ 1.6×10⁸, index(50) ≈ 2×10¹⁰.
**A per-rune keystream for even one 159-rune page is not computable.** The
sequence can only serve as a short repeating key. And the construction is
self-terminating — term 17 is 10,176 and term 18 is 19,866, against a book of
12,956 runes.

This was written down before running anything, not offered afterwards as an
excuse.

## Test 1 — as a key

Five parameter-free key derivations (cell values in reading order, cell values
in spiral order, the primes, the indices, the fourteen unbroken primes), × three
signs (additive, subtractive, Beaufort), × Atbash on/off, × the ᚠ interrupt rule
on/off = **60 configurations**, applied to page 15's 150 body runes and to all
159 including the heading.

Scored with an order-3 rune language model built from English 4-grams and the
solved pages.

| | score |
|---|---|
| nine solved pages under their **own published keys** | −3.256 … −2.963 |
| the same pages as **raw ciphertext** | −7.694 … −3.071 |
| **best of our 60 configurations** | **−6.886** |

Not close, below the midpoint of the raw-ciphertext range, and nothing readable.
**Null.**

## Test 2 — as positions

The indices (max 988), the primes (max 7817) and the cell values (max 4516) all
fit inside the 12,956-rune book, so each was read as a position list, over the
whole book and over page 15, 0- and 1-based:

```
indices book base0: HEOGIAYJTHAEEYEATOECOE     primes book base0: EOMFTHNPPGIJJJMEAIA
indices book base1: SHEOMSTHNNPGERANF          primes book base1: HEGIACTHIAOLAWCNHUJ
indices p15  base0: ULMAYLUIYOMI               primes p15  base0: LMEAOECUTHRF
indices p15  base1: FULMEAACUXTHUIA            primes p15  base1: ULAYNIIAHL
cells   book base0: OEWAYLUMULHTGAEBUM         cells  book base1: WGIAXFOEONGHAEAIWLLF
```

None reads. **Null.**

## What was deliberately not retried

Fibonacci and Lucas keystreams are **closed null in the prior record at any
start** (RiskAverse ledger §408, §426). They were not rerun, and the existence
of a Fibonacci-flavoured construction on one page is not new evidence that
would justify reopening them.

> A construction existing does not make it a cipher. This is the single easiest
> mistake available here, and the grid result must not become a licence for it.
