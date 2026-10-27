#!/usr/bin/env python3
"""Score a submission with the official competition metric (v17).

The CSV is read with ``dtype=str`` so the metric sees the exact decimal text
that would be submitted.  This matters: pandas' default float64 round-trip
truncates 20-50 digit coordinates and can turn a certified contact into a
~1e-15 overlap, after which the metric rejects the whole puzzle.

Usage:
    python scripts/official_score.py submission.csv [--out build/score.json]
"""
import argparse
import json
import os
import sys

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'metric'))
import metric  # noqa: E402  (official metric v17, pinned by sha256 in manifests/sources.json)


def score_csv(path, ns=None):
    """Return (official_total, rejected_ns, {n: L_text})."""
    sub = pd.read_csv(path, dtype=str, keep_default_na=False)
    sub['n'] = sub['n'].astype(int)
    sub['square_id'] = sub['square_id'].astype(int)
    if ns is not None:
        sub = sub[sub['n'].isin(ns)]
    puzzle_ns = sorted(sub['n'].unique())
    sol = pd.DataFrame({'id': range(len(puzzle_ns)), 'n': puzzle_ns})
    sub = sub.assign(id=range(len(sub)))

    total = metric.score(sol, sub, 'id')
    det = pd.read_csv('submission_details.csv', dtype={'n': int, 'L': str})
    det = det[det['n'].isin(puzzle_ns)]
    rejected = [int(r.n) for r in det.itertuples() if float(r.L) == 0.0]
    L = {int(r.n): r.L for r in det.itertuples()}
    return total, rejected, L


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('csv')
    ap.add_argument('--ns', default=None, help='comma-separated puzzle numbers')
    ap.add_argument('--out', default=None)
    a = ap.parse_args()

    ns = None if a.ns is None else [int(x) for x in a.ns.split(',')]
    total, rejected, L = score_csv(a.csv, ns)
    print(f'{a.csv}: official total = {total!r}  puzzles={len(L)}  rejected={len(rejected)}')
    if rejected:
        print('  rejected n:', rejected[:50])
    if a.out:
        os.makedirs(os.path.dirname(a.out) or '.', exist_ok=True)
        json.dump({'path': a.csv, 'total': total, 'rejected': rejected,
                   'L': {str(n): v for n, v in L.items()}}, open(a.out, 'w'))
        print('  wrote', a.out)


if __name__ == '__main__':
    main()
