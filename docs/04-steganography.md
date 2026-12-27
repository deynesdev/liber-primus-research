# 04 — Steganography audit

> **Prior art.** The 2014 solvers reached the same conclusion on the same
> 58,152-byte outputs during the original solve, in a file titled *"Final result
> of XOR started last night; images and MP3 - outguss noise.txt"*. What follows
> quantifies it for the Liber Primus page set. See
> [00 — Correction](00-correction.md).

**Status: closed for the unsolved pages.**

Outguess was Cicada's own tool in 2012, so a prior extraction over all 75 page
images (`cicada3301/tools/solvers/iddqd/lp_outguessed/`) was worth *auditing*
rather than redoing. Page numbering was reconciled by image hash first:
`cicada3301/NN.jpg` = LP page + 17 for the unsolved range, 73 of 75 images
matched exactly.

## What is actually embedded

| image | LP page | payload | verdict |
|---|---|---|---|
| 00, 01, 02 | cover, warning | 2,899 B — PGP signed message with a hex blob | **genuine** |
| 03 | welcome | 31,809 B — *"Let the text guide you."* plus an embedded JPEG (a line of runes with inset digits 5 and 3) | **genuine** |
| 04 | welcome 2 | 7,524 B binary | **genuine** |
| 08 | koan 1 | 140 B — *"For those who have fallen behind:"* and 28 letter pairs | **genuine** |
| 10–13 | loss of divinity | 1,234 B each — signed instructions, including *"post the three magic squares"* | **genuine** |
| 46 images | incl. every page 15 and most unsolved | empty | no payload |
| 19 images | several unsolved | 58,152 B each | **tool noise — see below** |

**Every genuine payload sits on a page that was already solved in 2014.**

## The false positives

Nineteen images yield 58,152 bytes apiece, which looks like a payload and is
not:

- **entropy 7.997 bits/byte**, with all 256 byte values present;
- the nineteen outputs share only a **53-byte prefix**, which is outguess's own
  framing;
- pairwise agreement beyond that prefix decays with distance — 16%, then 4.4%,
  then 2.5% — rather than holding, as it would for shared content.

This is the extraction tool's behaviour on images containing nothing. Anyone
re-running outguess across the book will see these and should not mistake them
for data.

## Conclusion

No unsolved page carries an outguess payload. **No further extraction was
attempted, because nothing in the artifacts motivated one** — an indiscriminate
steganography sweep over 56 images would generate exactly the kind of false
positive catalogued above.
