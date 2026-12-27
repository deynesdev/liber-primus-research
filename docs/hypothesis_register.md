# Hypothesis register — frozen 2026-12-27

Four categories, kept **separate** because they mean different things. A
hypothesis in one is not evidence about any other.

Corpus `feb15fbcf1ff5b9293e8a7e25f9dcd29a8be9b7cc86a43456a1a185cf115b29f`.

---

## A. REFUTED — the hypothesis itself failed on evidence

| id | hypothesis | how it died |
|---|---|---|
| R1 | Unsolved pages use a Vigenère/shift family over the Gematria alphabet | exhaustive; IoC 1.0000, unigrams flat (χ² 26.4/28) |
| R2 | ᚠ interrupt convention continues on the unsolved pages | rejected at **z −7.66** |
| R3 | Doublet deficit is a language artifact | uniform, rune-blind one-lag ban: 86 observed vs 446.7 expected, ≈ −17σ, lags 2–40 clean |
| R4 | Word lengths carry a natural-language signature (H1) | falsified on structure-preserving nulls |
| R5 | Page-15 grid supplies a keystream | 60 configurations; best −6.886 vs calibration −3.256…−2.963 |
| R6 | The 991-byte 2014 block is a raw RSA signature | 1,920 offset/endianness/modulus combinations, 0 PKCS#1 hits |
| R7 | Additive cipher over the two rule-built alphabets (H8) | best −6.981 vs registered threshold −4.000 |
| R8 | The four/five 256-byte strings combine (XOR or subtraction) | all 10 pairs null; flagged runs are garbage at the chance rate |
| R9 | Trailing whitespace in signed messages carries a hint | **unauthenticable by construction** — cleartext signatures strip it before hashing |
| R10 | The transcription is wrong, and that is why the pages resist | **9,425 glyphs verified, 0 transcription errors** |

## B. WITHDRAWN — our own claim, retracted by us

| id | withdrawn claim | why |
|---|---|---|
| W1 | "~15-page threshold, provably out of reach" | pairwise differencing discarded a factor of 22 |
| W2 | The inheritance-ceiling claim | unsound |
| W3 | "40% missing-key assessment" | **the figure never existed**; I introduced it and a priority was built on it |
| W4 | Avoidance-blind filler exclusion | circular — q_fire was fitted to the doublet count |
| W5 | Page-15 grid construction is novel | **prior art ×3**: mortlach 2016, `runeslatin.pdf`, `NUMBER SQUARE.docx` |
| W6 | A held-out test confirmed the grid sign convention | no held-out test existed; all 16 values were read off the page first |
| W7 | Grid-as-key rejection is novel | prior art in `jbo-tools/transformers.py` |
| W8 | The outguess tool-noise finding is novel | 2014 prior art in the Titanpad captures |
| W9 | Pages 49–51 analysis is novel | **prior art**: mortlach, 8 Dec 2016, in full |
| W10 | Base-60 is the encoding of pages 49–51 | an **unforced convention**; base-59 fits equally. Both give identical statistics, so the uniform-random verdict survives |
| W11 | `2013-01-opening-book-code.asc` is corrupt | **wrong** — missing one RFC 4880 blank line; all 21 messages are authentic |
| W12 | Two seeds are needed for the grid recurrence | artifact of Fibonacci containing 1 twice |

## C. CLOSED ON YIELD — not refuted; cannot produce information

| id | approach | why closed |
|---|---|---|
| C1 | Cross-page key reuse | model-dependent; the page-reset assumption has no primary support |
| C2 | Shared-pad depth inference | cannot recover its own planted pad — an **inference limit, not evidence against reuse** |
| C3 | Historical cribs | solved prose is originally composed; no source text exists to crib from |
| C4 | Key provenance | no private key or seed was ever published |
| C5 | Plaintext fragments | Cicada never published unsolved plaintext |
| C6 | Clue dependency | no dangling authentic clue exists |
| C7 | Artifact representation | red is typographic; one export batch; no higher-fidelity source on disk |
| C8 | Möbius-strip reading order | **unconstrained** — stopped by the free-parameter rule, not by evidence |

## D. UNVERIFIED — status unknown, inside or outside coverage

| id | item | why unverified |
|---|---|---|
| U1 | Page 0 word 1 = "YOURSELF" (community, 2016) | rests on the ᚠ convention our data rejects (R2); implied key matches no sequence |
| U2 | 1,665 page images | unindexed; runic, so OCR adds nothing over the transcriptions |
| U3 | 21 oversize JSON + 4 scanned PDFs | skipped by rule / no text layer |
| U4 | Red on the 21 1-bit grayscale scans | red flattened to black is **indistinguishable from no red**; only pages 67–68 genuinely tested |
| U5 | 76 count-mismatched lines (160 glyphs) | segmentation merges; outside the verified set |
| U6 | 3 unresolved lines (60 glyphs) | chunk 22/5, 55/7, 62/4 |

---

> Novelty assessment is limited to the indexed corpus and search methods
> documented in the corpus inventory. Scanned documents without OCR, unindexed
> image content, inaccessible archives and unprocessed binary artifacts remain
> outside the coverage boundary. Absence of a search result must not be
> interpreted as evidence that an idea has never been investigated.
