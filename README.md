<h1 align="center">Liber Primus — open research log</h1>

<p align="center">
  <em>A running, verifiable record of work on the 56 unsolved pages of Cicada 3301's Liber Primus.</em><br>
  <sub>Every claim here is reproducible from a script in this repository, or it is marked as inference.</sub>
</p>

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

| Subsystem | Status | Who | Detail |
|---|---|---|---|
| Page 15 number grid | 🟢 **Solved** | **us** | [how it was solved](docs/01-page15-grid.md) · [replication](docs/02-replication.md) |
| Grid as a cipher key | 🔴 **Rejected** | **us** | [60 configurations, all null](docs/06-grid-as-key.md) |
| Unsolved-page steganography | ⚫ **Closed** | **us** | [the audit](docs/04-steganography.md) |
| Pages 49–51 representation | 🟡 **Decoded** | prior + **us** | [base-60 encoding](docs/05-pages-49-51.md) |
| Components recurring elsewhere | ⚫ **No connection found** | **us** | [four tests, four nulls](docs/09-cross-page.md) |
| Unsolved runic plaintext | 🔵 **Open** | — | [next steps](docs/08-next-steps.md) |

---

## What we added

Four results, each with a script that reproduces it.

**The page-15 number grid is solved.** Every cell is `|3301 − p(index(k))|`,
laid out in an outward spiral, with the prime index stepping by Fibonacci. All
sixteen cells regenerate exactly. → [docs/01](docs/01-page15-grid.md)

**The magic-square reading of that grid is unsupported.** Its row sums are
12670, 12713, 12350 and 8250. Nothing sums to 3301 or 1033.

**Steganography on the unsolved pages is closed.** Every genuine outguess
payload sits on a *solved* page. The nineteen same-length blobs that look like
payloads are the tool's own noise. → [docs/04](docs/04-steganography.md)

**Pages 49–51 are not runic.** They encode 256 bytes in base 60.
→ [docs/05](docs/05-pages-49-51.md)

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
| [01 — The page-15 grid](docs/01-page15-grid.md) | how the construction was solved |
| [02 — Replication & discovery history](docs/02-replication.md) | every formula tried, including the rejected ones, and one post-hoc caveat |
| [03 — Indexing conventions](docs/03-indexing.md) | pinned against off-by-one |
| [04 — Steganography audit](docs/04-steganography.md) | real payloads vs tool noise |
| [05 — Pages 49–51](docs/05-pages-49-51.md) | the base-60 representation |
| [06 — Grid as a key](docs/06-grid-as-key.md) | the rejected hypothesis |
| [07 — Prior work](docs/07-prior-work.md) | what we inherited, and from whom |
| [08 — Next steps](docs/08-next-steps.md) | what is actually worth doing |
| [09 — Cross-page implications](docs/09-cross-page.md) | do the components recur? four tests, four nulls |

<sub>Statuses change only when a script in this repository changes with them.</sub>
