#!/usr/bin/env python3
"""Prove that the indexing convention behind the page-15 grid is unique.

Sweeps the plausible off-by-one variants — the first two indices, the Fibonacci
seed pair, and 0- vs 1-based prime numbering — and shows that only one
convention reproduces the sixteen primes, up to a consistent choice of base.
"""
TARGET = [2, 3, 5, 7, 13, 23, 43, 79, 149, 263, 463, 829, 1481, 2593, 4507, 7817]

def sieve(n):
    s = bytearray([1]) * (n + 1); s[0] = s[1] = 0
    for i in range(2, int(n ** .5) + 1):
        if s[i]: s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i, v in enumerate(s) if v]

P = sieve(20000)

def gen(i1, i2, fseed, base):
    ix = [i1, i2]; a, b = fseed
    while len(ix) < 16:
        ix.append(ix[-1] + a); a, b = b, a + b
    if min(ix) - base < 0 or max(ix) - base >= len(P): return None
    return [P[i - base] for i in ix]

if __name__ == '__main__':
    hits = []
    print(f'{"i1":>3} {"i2":>3} {"F seed":>8} {"base":>5}  reproduces the 16 primes')
    for i1 in (0, 1):
        for i2 in (1, 2):
            for fseed in ((1, 1), (1, 2), (2, 3)):
                for base in (0, 1):
                    m = gen(i1, i2, fseed, base) == TARGET
                    if m: hits.append((i1, i2, fseed, base))
                    print(f'{i1:3} {i2:3} {str(fseed):>8} {base:5}  {m}')
    print()
    print(f'matching conventions: {hits}')
    print('Both are the same convention, written 0-based and 1-based.')
    print('Every other seed or offset fails, so the convention is pinned.')
    assert len(hits) == 2
