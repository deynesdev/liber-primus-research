# 10 — Novelty protocol and coverage boundary

This repository made four false novelty claims in a single day. This page is the
standard that replaced the judgment that produced them.

## Four statuses, and only four

| Status | Meaning |
|---|---|
| **Prior art found** | Substantially the same work already exists. |
| **Extension** | Existing result, with a demonstrable additional contribution. |
| **No prior art found** | Searches completed within explicitly stated coverage. |
| **Unverified novelty** | Relevant corpus remains unindexed or inaccessible. |

**"No prior art found" is not evidence of novelty. It describes the search
outcome, not the historical truth.**

"New" is not a status. Every claim in this repository now carries one of the
four above:

| claim | status |
|---|---|
| page-15 grid construction | **Prior art found** (2016, twice over) |
| Fibonacci-prime-spiral reading | **Prior art found** (mortlach, 27 Sep 2016) |
| grid as a cipher key | **Prior art found** (`jbo-tools`) |
| 58,152-byte outguess output as noise | **Extension** (2014 conclusion, quantified here) |
| cross-page components vs pages 49–51 | **No prior art found** |

That is the whole ledger. There is no entry in the first column of a status
stronger than *Extension*.

## Coverage statement

Carried on every research report in this project:

> Novelty assessment is limited to the indexed corpus and search methods
> documented in the corpus inventory. Scanned documents without OCR, unindexed
> image content, inaccessible archives and unprocessed binary artifacts remain
> outside the coverage boundary. Absence of a search result must not be
> interpreted as evidence that an idea has never been investigated.

## The two gaps, kept visible

**No OCR.** Four copies of `vigeneretables.pdf` have no text layer, and all
1,665 page images are outside the index. **Until that changes, the corpus cannot
be described as fully text-indexed.** A claim that could live in a scanned
document is *Unverified novelty*, not *No prior art found*.

**Reasoning that never became code.** The coverage survey found **zero**
implementations of Zeckendorf representation and **zero** of magic-square
analysis. That means zero *found* — **not zero prior analysis**. The 15 and 25
discussion files are the more important half of that record, because
mathematical reasoning that was never executed leaves nothing to grep for.
Zeckendorf is the case in point: it is in the *title* of the 2016 post that
solved the page-15 grid, and no implementation of it exists in the corpus.

Neither gap is a lead. Both are coverage limitations.

## Corpus provenance

A prior-art search means nothing without the corpus it covered. Every experiment
records the `corpus_id` it searched, so a later reader can tell whether an
earlier search saw the same material.

**Corpus at freeze:**
`feb15fbcf1ff5b9293e8a7e25f9dcd29a8be9b7cc86a43456a1a185cf115b29f`
— 5,245 files, 3,101 extracted, 359 M characters, 2026-12-27.
