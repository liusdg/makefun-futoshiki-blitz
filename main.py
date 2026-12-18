#!/usr/bin/env python3
"""Futoshiki Blitz: solve inequality grids by propagation and backtracking."""
import os


def propagate(dom, n, less):
    changed = True
    while changed:
        changed = False
        for r in range(n):
            for c in range(n):
                if len(dom[r][c]) == 1:
                    v = next(iter(dom[r][c]))
                    for cc in range(n):
                        if cc != c and v in dom[r][cc]:
                            dom[r][cc].discard(v)
                            changed = True
                    for rr in range(n):
                        if rr != r and v in dom[rr][c]:
                            dom[rr][c].discard(v)
                            changed = True
        for r1, c1, r2, c2 in less:
            a, b = dom[r1][c1], dom[r2][c2]
            if not a or not b:
                return False
            drop_a = {x for x in a if x >= max(b)}
            drop_b = {x for x in b if x <= min(a)}
            if drop_a:
                a.difference_update(drop_a)
                changed = True
            if drop_b:
                b.difference_update(drop_b)
                changed = True
        for r in range(n):
            for c in range(n):
                if not dom[r][c]:
                    return False
    return True


def search(dom, n, less):
    if not propagate(dom, n, less):
        return None
    best = None
    size = n + 1
    for r in range(n):
        for c in range(n):
            k = len(dom[r][c])
            if 1 < k < size:
                size, best = k, (r, c)
    if best is None:
        return [[next(iter(dom[r][c])) for c in range(n)] for r in range(n)]
    r, c = best
    for v in sorted(dom[r][c]):
        copy = [[set(dom[rr][cc]) for cc in range(n)] for rr in range(n)]
        copy[r][c] = {v}
        found = search(copy, n, less)
        if found:
            return found
    return None


def format_grid(sol):
    return [' '.join(str(x) for x in row) for row in sol]


def solve(grid, n, less):
    dom = [[set(range(1, n + 1)) for _ in range(n)] for _ in range(n)]
    for r in range(n):
        for c in range(n):
            if grid[r][c]:
                dom[r][c] = {grid[r][c]}
    return search(dom, n, less)


def main():
    in_dir, out_dir = '/input', '/output'
    files = [f for f in os.listdir(in_dir) if not f.startswith('.')]
    if not files:
        return
    lines = open(os.path.join(in_dir, files[0]), encoding='utf-8').read().splitlines()
    t = int(lines[0])
    pos = 1
    out = []
    for _ in range(t):
        n, k = map(int, lines[pos].split())
        pos += 1
        grid = [list(map(int, lines[pos + r].split())) for r in range(n)]
        pos += n
        less = [tuple(map(int, lines[pos + i].split())) for i in range(k)]
        pos += k
        sol = solve(grid, n, less)
        out.extend(format_grid(sol))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, files[0].replace('.in', '.out')), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    main()
