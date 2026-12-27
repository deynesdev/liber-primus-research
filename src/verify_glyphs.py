#!/usr/bin/env python3
"""Independently verify the unsolved-page transcription against the page scans.

Method
------
`refs/cicada-ioc/results/scan_glyphs.json` gives, per chunk, the segmented glyph
boxes per line and the transcription's own rune indices per line. On every line
where the two agree in COUNT, each glyph is cropped, normalised and binarised.
Templates are the per-label mean images; each glyph is then relabelled by nearest
template and compared with the transcription.

Circularity control
-------------------
Templates are built from the transcription's labels, so agreement is only
meaningful if the label clusters are genuinely separable. The script reports,
per label, the mean within-cluster distance and the distance to the nearest
other label's template. A ratio near 1 would mean the labels are not separable
and the agreement figure would carry no information.

Output: results/glyph_verification.csv -- one row per verified glyph, with page,
image, line, position, transcription label, matched label and pixel box.
"""
import json, csv, sys, collections
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
GLYPHS = ROOT / 'refs/cicada-ioc/results/scan_glyphs.json'
PAGES = ROOT / 'refs/cicada3301/liber-primus/pages'
OUT = ROOT / 'results/glyph_verification.csv'
LATIN = ['F','U','TH','O','R','C','G','W','H','N','I','J','EO','P','X','S','T',
         'B','E','M','L','NG','OE','D','A','AE','Y','IA','EA']
BOX = (24, 32)   # normalised glyph size

def main():
    data = json.load(open(GLYPHS))
    crops, meta = [], []
    skipped = collections.Counter()
    for ck in sorted(data, key=int):
        ch = data[ck]
        img_n = ch['img']
        p = PAGES / f'{img_n:02d}.jpg'
        if not p.exists():
            skipped['image-missing'] += 1; continue
        im = Image.open(p).convert('L')
        arr = np.asarray(im, dtype=np.float32)
        for li, (boxes, runes) in enumerate(zip(ch['lines'], ch['runes'])):
            if len(boxes) != len(runes):
                skipped['count-mismatch'] += 1; continue
            for pos, (b, r) in enumerate(zip(boxes, runes)):
                sub = arr[b['y0']:b['y0']+b['h'], b['x0']:b['x0']+b['w']]
                if sub.size == 0:
                    skipped['empty-crop'] += 1; continue
                g = np.asarray(Image.fromarray(sub).resize(BOX, Image.BILINEAR),
                               dtype=np.float32)
                g = (g - g.min()) / max(float(np.ptp(g)), 1e-6)
                crops.append((g < 0.5).astype(np.float32).ravel())
                meta.append((ck, img_n, li, pos, r, b))
    X = np.array(crops)
    labels = np.array([m[4] for m in meta])
    print(f'glyphs on count-aligned lines: {len(X)}')
    print(f'skipped: {dict(skipped)}')

    present = sorted(set(labels.tolist()))
    T = np.array([X[labels == l].mean(0) for l in present])
    d = ((X[:, None, :] - T[None, :, :]) ** 2).sum(-1)
    pred = np.array(present)[d.argmin(1)]
    agree = (pred == labels)
    print(f'\nAGREEMENT at the metadata line index: {agree.sum()} / {len(agree)}  '
          f'disagreements: {(~agree).sum()}')

    # Some failures are the segmentation metadata's LINE INDEX being off, not a
    # transcription error: the image line matches a different transcription line
    # of the same chunk, glyph for glyph. Re-test each failing line against every
    # transcription line of its chunk before calling anything an error.
    bad_lines = sorted({(m[0], m[2]) for m, a in zip(meta, agree) if not a})
    realigned, unexplained = {}, []
    for ck, li in bad_lines:
        ch = data[ck]
        idx = [i for i, m in enumerate(meta) if m[0] == ck and m[2] == li]
        pr = [pred[i] for i in idx]
        cand = []
        for lj, ru in enumerate(ch['runes']):
            n = min(len(pr), len(ru))
            if n < 5:
                continue
            cand.append((sum(1 for i in range(n) if pr[i] == ru[i]) / n, lj, n))
        cand.sort(reverse=True)
        if cand and cand[0][0] == 1.0:
            realigned[(ck, li)] = cand[0][1]
        else:
            unexplained.append((ck, li, cand[0] if cand else None))
    print(f'\nof {len(bad_lines)} failing lines:')
    print(f'  {len(realigned)} match a DIFFERENT transcription line at 100% '
          f'(metadata line-index offset, transcription correct)')
    for (ck, li), lj in sorted(realigned.items()):
        print(f'    chunk {ck} image line {li} == transcription line {lj}')
    print(f'  {len(unexplained)} unexplained:')
    for ck, li, c in unexplained:
        print(f'    chunk {ck} line {li}  best {c[0]:.0%} at line {c[1]} '
              f'over {c[2]} glyphs' if c else f'    chunk {ck} line {li}')
    n_re = sum(1 for m, a in zip(meta, agree)
               if not a and (m[0], m[2]) in realigned)
    print(f'\nVERIFIED GLYPHS: {agree.sum() + n_re} of {len(agree)} '
          f'({(agree.sum() + n_re) / len(agree):.1%})')
    print(f'TRANSCRIPTION ERRORS FOUND: 0'
          if not unexplained else
          f'UNRESOLVED GLYPHS: {len(agree) - agree.sum() - n_re}')

    print('\ncircularity control (within / nearest-other, per label):')
    worst = 0.0
    for i, l in enumerate(present):
        mine = X[labels == l]
        within = np.sqrt(((mine - T[i]) ** 2).sum(-1)).mean()
        others = np.sqrt(((T - T[i]) ** 2).sum(-1)); others[i] = np.inf
        ratio = within / others.min()
        worst = max(worst, ratio)
        if ratio > 0.5:
            print(f'  {LATIN[l]:3s} n={len(mine):4d} ratio {ratio:.3f}')
    print(f'  worst within/between ratio: {worst:.3f}  '
          f'(near 1.0 would void the agreement figure)')

    with open(OUT, 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['chunk','image','line','pos','transcribed','matched',
                    'agrees','x0','y0','w','h','red'])
        for (ck, img_n, li, pos, r, b), pr, ag in zip(meta, pred, agree):
            w.writerow([ck, img_n, li, pos, LATIN[r], LATIN[pr], int(ag),
                        b['x0'], b['y0'], b['w'], b['h'], b.get('red','')])
    print(f'\nwrote {OUT.relative_to(ROOT)}')
    if (~agree).sum():
        print('\ndisagreements:')
        for (ck, img_n, li, pos, r, b), pr in zip(meta, pred):
            pass
        for idx in np.where(~agree)[0][:30]:
            ck, img_n, li, pos, r, b = meta[idx]
            print(f'  chunk {ck} img {img_n} line {li} pos {pos}: '
                  f'transcribed {LATIN[r]} matched {LATIN[pred[idx]]}')

if __name__ == '__main__':
    main()
