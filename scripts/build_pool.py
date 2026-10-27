#!/usr/bin/env python3
"""Build a per-puzzle index of the best layouts found in a sources tree.

This is the search step that produced ``manifests/selections.json``.  It scans
every CSV/NPZ/NPY under ``--sources``, measures each layout's bounding side in
float64 (fast screen only) and keeps the 40 best layouts per puzzle.

Float64 is used *only* for ranking here.  The final choice is made with the
official metric's per-puzzle L, and the winning layout's decimal text is copied
verbatim (see ``merge_final.py``).

Usage:
    python scripts/build_pool.py --sources sources --out build/pool.json
"""
import argparse
import csv
import glob
import json
import os
import sys
from collections import defaultdict

import numpy as np

CORNERS = np.array([[1, 1], [-1, 1], [-1, -1], [1, -1]], dtype=float) * 0.5


def side_np(pxy):
    p = np.asarray(pxy, dtype=float)
    c, s = np.cos(p[:, 2]), np.sin(p[:, 2])
    x = p[:, None, 0] + CORNERS[None, :, 0] * c[:, None] - CORNERS[None, :, 1] * s[:, None]
    y = p[:, None, 1] + CORNERS[None, :, 0] * s[:, None] + CORNERS[None, :, 1] * c[:, None]
    return float(max(x.max() - x.min(), y.max() - y.min()))


def scan_csv(path, best):
    rows = defaultdict(list)
    try:
        with open(path, encoding='utf-8', errors='replace', newline='') as f:
            reader = csv.DictReader(f)
            fields = {x.lower() for x in (reader.fieldnames or [])}
            if not {'n', 'x', 'y', 'angle'} <= fields:
                return 0
            for row in reader:
                n = int(row['n'])
                if 1 <= n <= 1000:
                    rows[n].append((float(row['x']), float(row['y']), float(row['angle'])))
    except Exception as e:  # noqa: BLE001 - a malformed public file should not stop the scan
        print(f'  skip {path}: {e}')
        return 0
    count = 0
    for n, p in rows.items():
        if len(p) != n:
            continue
        best[n].append((side_np(p), path))
        count += 1
    return count


def scan_npz(path, best):
    count = 0
    z = np.load(path, allow_pickle=True)
    for key in z.keys():
        if not key.startswith('n'):
            continue
        try:
            n = int(key[1:])
        except ValueError:
            continue
        arr = z[key]
        if getattr(arr, 'shape', None) != (n, 3):
            continue
        best[n].append((side_np(arr), f'{path}:{key}'))
        count += 1
    return count


def scan_npy(path, best):
    base = os.path.basename(path)
    if not (base.startswith('n') and base.endswith('.npy')):
        return 0
    try:
        n = int(base[1:-4])
    except ValueError:
        return 0
    arr = np.load(path)
    if arr.shape != (n, 3):
        return 0
    best[n].append((side_np(arr), path))
    return 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--sources', default='sources')
    ap.add_argument('--out', default='build/pool.json')
    ap.add_argument('--min-bytes', type=int, default=20_000,
                    help='skip tiny CSVs (usually partial submissions)')
    ap.add_argument('--keep', type=int, default=40)
    a = ap.parse_args()

    best = defaultdict(list)
    files = sorted(glob.glob(os.path.join(a.sources, '**', '*'), recursive=True))
    n_files = 0
    for path in files:
        if not os.path.isfile(path):
            continue
        try:
            size = os.path.getsize(path)
        except OSError:
            continue
        if path.endswith('.csv') and size >= a.min_bytes:
            count = scan_csv(path, best)
        elif path.endswith('.npz'):
            count = scan_npz(path, best)
        elif path.endswith('.npy'):
            count = scan_npy(path, best)
        else:
            continue
        if count:
            n_files += 1
            print(f'{count:5d} {path}')

    pool = {str(n): sorted(v)[:a.keep] for n, v in best.items()}
    os.makedirs(os.path.dirname(a.out) or '.', exist_ok=True)
    json.dump({'format_version': 1,
               'note': 'Best layouts per n by float64 side. Ranking only; '
                       'final selection uses the official metric and verbatim text.',
               'pool': pool}, open(a.out, 'w'))
    print(f'\nfiles used: {n_files}, puzzles: {len(pool)} -> {a.out}')
    if len(pool) != 1000:
        print('WARNING: pool does not cover all 1000 puzzles')
        sys.exit(1)


if __name__ == '__main__':
    main()
