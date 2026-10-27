#!/usr/bin/env python3
"""Fast float64 screen: per-puzzle side L and comparison with a baseline.

This is NOT the official metric -- use ``official_score.py`` for the number that
counts.  It is a cheap way to rank hundreds of candidate CSVs and find where a
merge might help.

Usage:
    python scripts/score_csvs.py baseline.csv candidate1.csv ...

Writes build/scores/<slug>.json with per-n float64 L and prints a summary
(delta and sum of positive per-puzzle gains vs the baseline).
"""
import csv
import json
import math
import os
import re
import sys
import time
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUTDIR = os.path.join(ROOT, 'build', 'scores')

CORNERS = ((0.5, 0.5), (-0.5, 0.5), (-0.5, -0.5), (0.5, -0.5))


def side(p):
    xs, ys = [], []
    for x, y, a in p:
        c, s = math.cos(a), math.sin(a)
        for ux, uy in CORNERS:
            xs.append(x + ux * c - uy * s)
            ys.append(y + ux * s + uy * c)
    return max(max(xs) - min(xs), max(ys) - min(ys))


def read_sub(path):
    rows = defaultdict(list)
    maxang = 0.0
    bad = 0
    with open(path, encoding='utf-8', errors='replace', newline='') as f:
        reader = csv.reader(f)
        header = next(reader)
        for row in reader:
            if not row:
                continue
            try:
                n, sid = int(row[1]), int(row[2])
                x, y, a = float(row[3]), float(row[4]), float(row[5])
            except Exception:  # noqa: BLE001
                bad += 1
                continue
            rows[n].append((sid, x, y, a))
            maxang = max(maxang, abs(a))
    return header, rows, maxang, bad


def score(path):
    t0 = time.time()
    header, rows, maxang, bad = read_sub(path)
    Ls = {}
    wrong = []
    for n in rows:
        p = [(x, y, a) for _, x, y, a in sorted(rows[n])]
        if len(p) != n:
            wrong.append((n, len(p)))
        Ls[n] = side(p)
    missing = [n for n in range(1, 1001) if n not in rows]
    total = sum(Ls[n] / math.sqrt(n) - 1 for n in Ls)
    total += sum(math.ceil(math.sqrt(n)) / math.sqrt(n) - 1 for n in missing)
    slug = re.sub(r'[^A-Za-z0-9_.-]+', '_', os.path.relpath(path, ROOT))
    os.makedirs(OUTDIR, exist_ok=True)
    with open(os.path.join(OUTDIR, slug + '.json'), 'w') as f:
        json.dump({'path': path, 'header': header, 'rows': sum(len(v) for v in rows.values()),
                   'puzzles': len(rows), 'missing': missing, 'wrong': wrong,
                   'max_abs_angle': maxang, 'bad_rows': bad, 'total_float': total,
                   'L': {str(n): Ls[n] for n in Ls}}, f)
    print(f'{path}: rows={sum(len(v) for v in rows.values())} puzzles={len(rows)} '
          f'missing={len(missing)} wrong={len(wrong)} maxang={maxang:.6f} '
          f'total={total:.12f} time={time.time()-t0:.1f}s')
    return total, Ls


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return
    base_total, base = score(sys.argv[1])
    print('\nSummary (gain = sum of positive per-n improvements vs baseline):')
    for path in sys.argv[2:]:
        total, Ls = score(path)
        better = sum(1 for n in base if n in Ls and Ls[n] < base[n] - 1e-12)
        worse = sum(1 for n in base if n in Ls and Ls[n] > base[n] + 1e-12)
        gain = sum(max(0.0, base[n] - Ls[n]) / math.sqrt(n) for n in base if n in Ls)
        print(f'  delta={total-base_total:+.12f} better={better} worse={worse} '
              f'best-of-gain={gain:.12f}')


if __name__ == '__main__':
    main()
