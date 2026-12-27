<h1 align="center">Liber Primus — open research log</h1>

<p align="center">
  <em>A running, verifiable record of work on the 56 unsolved pages of Cicada 3301's Liber Primus.</em><br>
  <sub>Every claim here is reproducible from a script in this repository, or it is marked as inference.</sub>
</p>

> ### 🔒 Campaign frozen, 2026-12-27
> **No unsolved page was deciphered — the original objective is unmet.** What
> this repository holds is a verified construction that belongs to the 2016
> community record, four corrected false-novelty claims, and a reproducible
> research standard. Claims now carry one of four statuses, and
> **"no prior art found" is not evidence of novelty**:
> **[10 — Novelty protocol and coverage boundary](docs/10-novelty-protocol.md)**.

> ### ⚠️ Correction, 2026-12-27
> An earlier version of this README claimed the page-15 grid construction as a
> new result. **It is not ours — it was published in 2016** by mortlach
> ("The Fibonacci-Prime-Spiral", 27 September 2016) and in the solver file
> `runeslatin.pdf`. The claim rested on searching one archive; both sources were
> in this project's own `refs/` directory the whole time. There was also **no
> held-out test** — all sixteen cells were read off the page at the start.
> Full account: **[00 — Correction](docs/00-correction.md)**.

---

## Where things stand

### Encrypted runic plaintext recovered

```
░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░   0 %      0 of 56 pages
```

**No unsolved page has been deciphered — not by us, not by anyone.** That number
is the one that matters, and nothing below changes it.

### Subsystems

```
█████████████████████████████████░░░░░░░   5 of 6 resolved
```
```
of which discovered here: 1 of 5 — a weak null. The rest is prior work.
```

| Subsystem | Status | Who | Detail |
|---|---|---|---|
| Page 15 number grid | 🟢 **Solved** | **mortlach, 2016** | [the construction](docs/01-page15-grid.md) · [our error](docs/00-correction.md) |
| Grid as a cipher key | 🔴 **Rejected** | prior work; reconfirmed here | [60 configurations, all null](docs/06-grid-as-key.md) |
| Unsolved-page steganography | ⚫ **Closed** | prior work, 2014 | [the audit](docs/04-steganography.md) |
| Pages 49–51 representation | 🟡 **Decoded** | prior work | [base-60 encoding](docs/05-pages-49-51.md) |
| Components recurring elsewhere | ⚫ **No connection found** | **us** | [four tests, four nulls](docs/09-cross-page.md) |
| Unsolved runic plaintext | 🔵 **Open** | — | [next steps](docs/08-next-steps.md) |

---

## What we added

Less than this README first claimed. Stated with deliberate caution, because
the same confidence was misplaced once already.

**The construction's components do not recur** in the only other numerals in the
book. Four registered tests, four nulls — and a null with little power, which
the document says so itself. → [docs/09](docs/09-cross-page.md)

**Also a reconfirmation:** the 58,152-byte outguess blobs are tool noise — the
2014 solvers reached that during the original solve, in a file titled
*"outguss noise"*. We quantified it on the Liber Primus page set; the conclusion
was theirs. → [docs/04](docs/04-steganography.md)

**Independently reconfirmed, not discovered:** that the grid is not a magic
square (the 2016 solver file had already computed the row sums), the base-60
reading of pages 49–51 (the 2014 release shipped its own decoded files), and the
rejection of the grid as a cipher key — `jbo-tools/transformers.py` in this
field's own archive already implements `Page15FuncPrimesTransformer`,
`Page15FiboPrimesTransformer` and `SpiralSquareKeystreamTransformer`, and runs
them over every unsolved section.

## What was already known

Credited separately, because it is not ours. → [docs/07-prior-work.md](docs/07-prior-work.md)

Nine pages solved by the community in 2014. The 1.24-billion-test
pre-registered ledger at [RiskAverse Technology](https://www.riskaversetechnology.company/work/liber-primus),
which closed 46 of 76 lanes null. The three stream laws, the key-skip rule, the
ᚠ interrupt convention, and the transcriptions this work depends on.

## What we are not doing

The grid's existence is **not** a reason to reopen Fibonacci or Lucas keystream
searches. Those are closed null in the prior record at any start, the grid fails
as a key under every configuration we registered, and its index sequence cannot
be computed far enough to key even one page. A construction existing does not
make it a cipher.

---

## Reproducing

```bash
python3 src/verify_p15_grid.py      # regenerates all 16 grid cells, exits 0
python3 src/verify_indexing.py      # proves the indexing convention is unique
```

## Index

| | |
|---|---|
| [00 — **Correction**](docs/00-correction.md) | **the grid construction is not ours; prior art from 2016** |
| [01 — The page-15 grid](docs/01-page15-grid.md) | the construction, and how it reads out |
| [02 — Discovery history](docs/02-replication.md) | what we actually did, and why it was not a predictive test |
| [03 — Indexing conventions](docs/03-indexing.md) | pinned against off-by-one |
| [04 — Steganography audit](docs/04-steganography.md) | real payloads vs tool noise |
| [05 — Pages 49–51](docs/05-pages-49-51.md) | the base-60 representation |
| [06 — Grid as a key](docs/06-grid-as-key.md) | the rejected hypothesis |
| [07 — Prior work](docs/07-prior-work.md) | what we inherited, and from whom |
| [08 — Next steps](docs/08-next-steps.md) | what is actually worth doing |
| [09 — Cross-page implications](docs/09-cross-page.md) | do the components recur? four tests, four nulls |
| [10 — **Novelty protocol**](docs/10-novelty-protocol.md) | **four statuses, the coverage boundary, corpus provenance** |

## Coverage statement

Novelty assessment is limited to the indexed corpus and search methods
documented in the corpus inventory. Scanned documents without OCR, unindexed
image content, inaccessible archives and unprocessed binary artifacts remain
outside the coverage boundary. Absence of a search result must not be
interpreted as evidence that an idea has never been investigated.

**Corpus:** `feb15fbcf1ff5b9293e8a7e25f9dcd29a8be9b7cc86a43456a1a185cf115b29f`
— 5,245 files, 3,101 extracted, 2026-12-27.

<sub>Statuses change only when a script in this repository changes with them.</sub>

## Status: dormant

The investigation is **frozen, not abandoned**. 0 of 56 pages deciphered.

- [Dormant research protocol](docs/dormant_research_protocol.md) — the baseline, reopening triggers, monitoring
- [Hypothesis register](docs/hypothesis_register.md) — refuted, withdrawn, closed and unverified, kept separate
- [Evidence dependency map](docs/evidence_dependency_map.md) — what each closed approach would need to reopen

**The transcription is verified.** 9,425 of 9,485 glyphs on count-aligned lines
were independently re-read from the page scans against the transcription, with
**0 transcription errors** (`src/verify_glyphs.py`). That removes "the
transcription is wrong" as an explanation for why these pages resist decoding.

Reopening requires satisfying a stated evidence requirement. Difficulty is not a
reason to stop, and frustration is not a reason to reopen.
