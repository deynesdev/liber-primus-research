# Evidence dependency map — frozen 2026-12-27

For each remaining approach: what information it needs, whether the corpus has
it, what was checked, why it closed, and **the specific new evidence that would
justify reopening it**.

**Reopening rule: an approach is reopened only when its own stated evidence
requirement is satisfied. Difficulty is not a reason to stop, and frustration is
not a reason to reopen.**

Corpus `feb15fbcf1ff5b9293e8a7e25f9dcd29a8be9b7cc86a43456a1a185cf115b29f`.

---

## 1. Key recovery — the cipher key for any unsolved section

- **Needs:** key material, or a derivation reproducible from published artifacts.
- **In corpus?** **No.** Only the 4096-bit public key and the per-solver 2012/2014 RSA, both already factored and both yielding a number, not prose.
- **Checked:** packet-level parse of the key and all 21 signed messages (no notation packets, no policy URI, no comments); grep of all `refs/` for private key material; prior sweeps of key-material keystreams (145 M + 10.7 M tests, null).
- **Closed because:** the information was never published.
- **REOPEN IF:** authenticated key material appears, signed by `7A35090F` or served from a Cicada host — **and the signature verifies locally**.

## 2. Crib attack — known plaintext at a known rune position

- **Needs:** an independently sourced plaintext fragment, or a source text Cicada quoted.
- **In corpus?** **No.** The solved prose is originally composed.
- **Checked:** every 4- and 5-word shingle of 726 solved words against 782,699 words across 12 texts; 35 Cicada-published phrases at every position (1,154 hits vs 1,158 expected by chance); all claimed community fragments.
- **Closed because:** no source text exists, and word-length agreement alone carries zero information at 2,900 words.
- **REOPEN IF:** a plaintext fragment is attested by a primary artifact, **not** by word-length agreement, and anchors to specific rune positions.

## 3. Cross-page key reuse

- **Needs:** evidence that the key resets per page or per section.
- **In corpus?** **No primary support.** The reset assumption entered because it made the hypothesis testable.
- **Checked:** feasibility maths, synthetic validation, depth inference, four cross-page tests on the page-15 bytes.
- **Closed because:** model-dependent and inference-limited. **Reuse is not disproved** — the method cannot recover a planted pad.
- **REOPEN IF:** primary material establishes the key-reset boundary, **or** a detector demonstrably recovers a planted pad at the relevant depth. Do not reopen on a new EM variant alone.

## 4. Steganographic / container channel

- **Needs:** a payload or container anomaly on an **unsolved** page.
- **In corpus?** **No.** Outguess payloads exist only on 2014-solved pages. All 58 unsolved pages are one export batch (identical DQT, q=92, APP2/ICC). All mirrors byte-identical.
- **Checked:** container audit of every page; trailing-byte scan (only `pages/05.jpg`, a solved page, and that is 2014 prior art).
- **Closed because:** no higher-fidelity source exists on disk.
- **REOPEN IF:** an original artifact surfaces that is **not** byte-identical to the archived copies.

## 5. Typographic channel (red glyphs, layout)

- **Needs:** a layout feature that is systematic rather than typographic.
- **In corpus?** Inventory exists; **the feature does not.** 24 of 25 red runs begin at reading-order position 0 or continue an open run. No drop caps: fixed-width font, line-initial glyphs match their own rune type to within 1 px over 439 lines.
- **Closed because:** red marks line starts on the colour scans.
- **REOPEN IF:** colour is recovered from the 21 1-bit grayscale scans (U4) and the red positions there break the typographic rule.

## 6. Transcription error as the obstacle

- **Needs:** a demonstrated error.
- **In corpus?** **Refuted.** 9,425 of 9,485 glyphs on count-aligned lines verified against the scans; **0 transcription errors**. Every failure traces to `scan_glyphs.json` line indexing or glyph segmentation.
- **REOPEN IF:** a decode hinges on one of the 76 count-mismatched lines (U5) or the 3 unresolved lines (U6). Re-segmentation is then justified **for that line only**.

## 7. Cipher-family search

- **Needs:** a concrete reason to prefer a family, from an artifact.
- **In corpus?** The families an artifact pointed at are exhausted, including the two rule-built alphabets from the scanned table.
- **Closed because:** the standing rule — **no new cipher families without a concrete reason, no parameter sweeps without pre-registered decision criteria.**
- **REOPEN IF:** an original clue establishes a previously unknown key derivation or cipher form. **A family that merely has not been tried is not a reason.**

---

## What would NOT justify reopening anything

- A community claim without a verifying signature or a primary artifact.
- A statistical anomaly in an untested family, absent an artifact pointing at it.
- A reposted or paraphrased version of material already indexed.
- The absence of a search result. **That describes the search, not the history.**
- Having run out of other options.

---

> Novelty assessment is limited to the indexed corpus and search methods
> documented in the corpus inventory. Scanned documents without OCR, unindexed
> image content, inaccessible archives and unprocessed binary artifacts remain
> outside the coverage boundary. Absence of a search result must not be
> interpreted as evidence that an idea has never been investigated.
