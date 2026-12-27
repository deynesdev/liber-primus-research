#!/usr/bin/env python3
"""Regenerate the LP page-15 number grid from the derived rule alone and
compare it, cell for cell, with the published transcription.

Rule:  cell(k) = |3301 - p(index(k))|
       index(1)=1, index(2)=2, index(k+1)=index(k)+F(k-1), F=1,1,2,3,5,8,...
Layout: outward spiral from the centre of the 4x4, cell k at spiral step k.

Usage: python3 verify_p15_grid.py
"""
import sys, os

def sieve(n):
    s = bytearray([1]) * (n + 1); s[0] = s[1] = 0
    for i in range(2, int(n ** .5) + 1):
        if s[i]: s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i, v in enumerate(s) if v]

def indices(n):
    """index(1)=1, index(2)=2, index(k+1)=index(k)+F(k-1)."""
    out = [1, 2]; a, b = 1, 1
    while len(out) < n:
        out.append(out[-1] + a); a, b = b, a + b
    return out[:n]

def spiral_4x4():
    """Outward spiral from the centre cell (1,1) of a 4x4, as (row,col) in order."""
    r, c = 1, 1; out = [(r, c)]
    steps = [(0, 1), (1, 0), (0, -1), (0, -1), (-1, 0), (-1, 0),
             (0, 1), (0, 1), (0, 1), (1, 0), (1, 0), (1, 0), (0, -1), (0, -1), (0, -1)]
    for dr, dc in steps:
        r += dr; c += dc; out.append((r, c))
    return out

def build():
    P = sieve(20000)
    ix = indices(16)
    grid = [[None] * 4 for _ in range(4)]
    for k, (r, c) in enumerate(spiral_4x4()[:16]):
        grid[r][c] = abs(3301 - P[ix[k] - 1])
    return grid, ix, [P[i - 1] for i in ix]

PUBLISHED = [[3258, 3222, 3152, 3038],
             [3278, 3299, 3298, 2838],
             [3288, 3294, 3296, 2472],
             [4516, 1206,  708, 1820]]

def transcription_grid():
    """Read the grid straight out of the LiberPrayground transcription."""
    p = os.path.join(os.path.dirname(__file__), '..', 'refs',
                     'LiberPrayground', 'pages', 'p15-22.txt')
    rows = []
    for line in open(p, encoding='utf-8'):
        nums = [int(x) for x in line.replace('⁘', ' ').split() if x.isdigit()]
        if len(nums) == 4: rows.append(nums)
        if len(rows) == 4: break
    return rows

def fib_form():
    """The simpler equivalent statement, from NUMBER SQUARE.docx (prior art):

    prime order is 0-based (P0 = 2), and the orders are the DISTINCT Fibonacci
    numbers 0, 1, 2, 3, 5, 8, ... (the standard sequence with its duplicated 1
    taken once). The two-seed recurrence used above is an artefact of that
    duplicate, not a feature of the construction.
    """
    fib, seen = [], set()
    a, b = 0, 1
    while len(fib) < 16:
        if a not in seen: fib.append(a); seen.add(a)
        a, b = b, a + b
    P = sieve(20000)                      # P[0] = 2, i.e. prime order 0-based
    return fib, [abs(3301 - P[f]) for f in fib]


if __name__ == '__main__':
    grid, ix, pr = build()
    src = transcription_grid()
    print('prime indices :', ix)
    print('primes        :', pr)
    print()
    print('regenerated          transcription        match')
    ok = True
    for g, s in zip(grid, src):
        m = (g == s); ok &= m
        print(f'  {str(g):22s} {str(s):22s} {m}')
    print()
    print(f'hard-coded reference matches transcription: {src == PUBLISHED}')
    print(f'ALL 16 CELLS REGENERATED EXACTLY: {ok and src == PUBLISHED}')

    fib, cells = fib_form()
    print('\n== simpler equivalent form (prior art: NUMBER SQUARE.docx) ==')
    print('prime orders, 0-based, = the DISTINCT Fibonacci numbers:')
    print(' ', fib)
    print('cells:', cells)
    print('agrees with the two-seed form:',
          cells == [abs(3301 - sieve(20000)[i - 1]) for i in indices(16)])

    sys.exit(0 if ok else 1)
