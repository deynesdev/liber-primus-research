# Dormant research protocol — Liber Primus

**Frozen 2026-12-27.** The project is **dormant, not abandoned.** The objective is
unchanged: **recover the exact plaintext of at least one of the 56 unsolved
pages.** 0 of 56 are deciphered.

**No claim of decipherment is permitted without reproducible verification.**

Corpus `feb15fbcf1ff5b9293e8a7e25f9dcd29a8be9b7cc86a43456a1a185cf115b29f`
— 5,245 files, 3,101 extracted, inventory sha256 `053b1cc4…`.

---

## 1. The frozen baseline

| artifact | file |
|---|---|
| corpus inventory | `corpus_inventory.csv` + `corpus_version.json` |
| hypothesis register | `hypothesis_register.md` — refuted / withdrawn / closed / unverified, **kept separate** |
| evidence dependency map | `evidence_dependency_map.md` — reopening requirements |
| machine-readable inventory | `readiness_inventory.json` — 41 scripts + 41 results, each sha256 |
| verified transcription | `glyph_verification.csv` — **one row per glyph, with page, image, line, position and pixel box** |
| corrected ledger | `final_report.md`, `phase9_synthesis.md` |

Verify the freeze is intact:

```bash
cd /mnt/NVMe/github/cicada-lp
.venv/bin/python src/corpus_version.py --verify feb15fbcf1ff5b9293e8a7e25f9dcd29a8be9b7cc86a43456a1a185cf115b29f
.venv/bin/python src/verify_glyphs.py
.venv/bin/python src/verify_p15_grid.py
.venv/bin/python src/verify_indexing.py
.venv/bin/python src/test_prior_art.py
```

### The transcription verification, preserved

Rebuilt from source at freeze time, because the original audit left a prose
report and **no data**.

- **9,485 glyphs** on the 433 lines where glyph count and transcription agree.
- **9,425 verified (99.4%)** — 72.7% of all 12,956 unsolved runes.
- **0 transcription errors found.**
- 8 lines matched a *different* transcription line at **100%** — a line-index
  offset in `scan_glyphs.json`, not a transcription error.
- 3 lines unresolved (60 glyphs): chunk 22/5, 55/7, 62/4. Chunk 62 line 4 is a
  proven glyph off-by-one (92% at k=+1).
- **Circularity control:** templates are built from the transcription's own
  labels, so agreement means nothing unless the label clusters separate. Worst
  within/between ratio **0.682**; near 1.0 would void the figure.

This **refutes** "the transcription is wrong" as an explanation for the corpus's
resistance.

> Correction to the record: the earlier audit reported 8,885 glyphs, 404 lines
> and 23 flags on one line. The rebuild finds 9,485 glyphs on 433 lines with 227
> flags on **eleven** lines. The substantive conclusion is unchanged and better
> supported; the earlier figures came from a stricter pre-filter and
> under-reported the problem lines by a factor of eleven.

## 2. Reopening triggers

Resume active research only when **at least one** occurs:

1. New **authenticated** key material becomes available.
2. A credible plaintext crib is **independently** identified.
3. An original clue establishes a previously unknown key derivation.
4. New primary material **contradicts an assumption** underlying a closed hypothesis.
5. A reproducible discovery establishes a concrete connection to an unsolved page.

Each closed approach additionally states **its own** requirement in
`evidence_dependency_map.md`. **Satisfy that requirement, not merely a trigger.**

### Not triggers

A community claim without a verifying signature or primary artifact; a
statistical anomaly in an untried family; a repost or paraphrase of indexed
material; the absence of a search result; or having run out of other ideas.

## 3. Monitoring

Weekly, **Mondays 09:05 local**, scheduled task
`liber-primus-evidence-monitor`. It checks for newly authenticated
communications, recovered artifacts, newly accessible archives, authenticated
keys or signatures, and new source documents named by original clues.

It **reports only material changes**. The normal outcome is one line saying
nothing changed. The task is forbidden from running experiments or reopening a
closed approach; it reports whether a requirement looks satisfied and leaves the
decision to a person.

Authentication is the whole job: signed by `7A35090F` and verifying, served from
a Cicada host, or checkable byte-for-byte against the archive. Everything else is
community speculation and must be labelled as such. Scheduled runs happen only
while the app is open and the machine awake; a run more than 7 days late is
skipped.

**Signature-checking gotchas**, both learned the hard way: cleartext signatures
**strip trailing whitespace before hashing**, so whitespace "hints" can never be
authenticated; and a missing blank line after the `Hash:` header produces a
**spurious BAD signature** on an otherwise authentic message.

## 4. Standing rules that survive the freeze

- Separate **verified fact / hypothesis / assumption / speculation**. Always.
- Four novelty statuses: `Prior art found`, `Extension`, `No prior art found`,
  `Unverified novelty`. **"No prior art found" describes the search, not the
  history.** Search the index before claiming anything new — five of our claims
  turned out to be prior art.
- No new cipher families without a concrete reason from an artifact. No
  parameter sweeps without pre-registered decision criteria.
- **Calibrate a threshold before registering it.** An entropy threshold of 7.0
  on 256 bytes can never fire; expected entropy is ≈ 7.17.
- A decoder's failure is **not** evidence that its hypothesis is false.
- Keep negative results and retractions in the record.
- Record exact commands, parameters, seeds and outputs.
- A defensible negative beats a positive produced by optimization bias.

## 5. Coverage statement

> Novelty assessment is limited to the indexed corpus and search methods
> documented in the corpus inventory. Scanned documents without OCR, unindexed
> image content, inaccessible archives and unprocessed binary artifacts remain
> outside the coverage boundary. Absence of a search result must not be
> interpreted as evidence that an idea has never been investigated.

Known gaps, carried forward deliberately: 1,665 unindexed page images; 21
oversize JSON and 4 scanned PDFs; colour on the 21 1-bit grayscale scans, where
red flattened to black is indistinguishable from no red; 76 count-mismatched
lines (160 glyphs) outside the verified set.
