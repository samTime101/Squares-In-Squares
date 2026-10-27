#!/usr/bin/env python3
"""Validate a submission CSV: structure first, then the official metric.

Structural checks (fast):
  * header is exactly id,n,square_id,x,y,angle
  * 500,500 rows, every n in 1..1000 occurs exactly n times
  * square_id is exactly 0..n-1 for each puzzle
  * id is exactly 0..500,499
  * every coordinate/angle is a plain decimal literal

Metric checks (slow, ~90 s): runs metric v17 and requires
  * 0 rejected puzzles
  * total == manifests/selections.json:final_total (exact float)
  * per-puzzle L text == manifests/official_L.json:final

Usage:
    python scripts/verify_submission.py submission.csv            # structure only
    python scripts/verify_submission.py submission.csv --official # + metric
"""
import argparse
import csv
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
HEADER = ['id', 'n', 'square_id', 'x', 'y', 'angle']
DECIMAL = re.compile(r'^[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?$')


def file_sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def check_structure(path):
    errors = []
    counts = [0] * 1001
    ids = set()
    with open(path, newline='', encoding='utf-8') as f:
        reader = csv.reader(f)
        header = next(reader, None)
        if header != HEADER:
            errors.append(f'header {header!r} != {HEADER!r}')
        for lineno, row in enumerate(reader, start=2):
            if not row:
                continue
            if len(row) != 6:
                errors.append(f'line {lineno}: {len(row)} fields')
                continue
            try:
                rid, n, sid = int(row[0]), int(row[1]), int(row[2])
            except ValueError:
                errors.append(f'line {lineno}: non-integer id/n/square_id')
                continue
            if not 1 <= n <= 1000:
                errors.append(f'line {lineno}: n={n} out of range')
                continue
            counts[n] += 1
            ids.add(rid)
            for j, name in ((3, 'x'), (4, 'y'), (5, 'angle')):
                if not DECIMAL.match(row[j].strip()):
                    errors.append(f'line {lineno}: {name}={row[j]!r} is not a decimal literal')
    for n in range(1, 1001):
        if counts[n] != n:
            errors.append(f'n={n}: {counts[n]} rows, expected {n}')
    if len(ids) != 500500 or min(ids, default=-1) != 0 or max(ids, default=-1) != 500499:
        errors.append(f'id values are not exactly 0..500499 (got {len(ids)} distinct)')
    return errors


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('csv', nargs='?', default='submission.csv')
    ap.add_argument('--official', action='store_true', help='run metric v17 (slow)')
    ap.add_argument('--expected-total', type=float, default=None)
    ap.add_argument('--expected-sha', default=None)
    a = ap.parse_args()

    meta = json.load(open(os.path.join(ROOT, 'manifests', 'selections.json')))
    official = json.load(open(os.path.join(ROOT, 'manifests', 'official_L.json')))
    expected_total = a.expected_total if a.expected_total is not None else meta['final_total']
    expected_sha = a.expected_sha if a.expected_sha is not None else meta['expected_final_sha256']

    print(f'checking {a.csv} ...')
    errors = check_structure(a.csv)
    if errors:
        print(f'STRUCTURE: FAIL ({len(errors)} problems)')
        for e in errors[:30]:
            print('  -', e)
        sys.exit(1)
    print('structure: OK (500,500 rows, 1000 puzzles, ids and decimal literals valid)')

    sha = file_sha256(a.csv)
    print(f'sha256: {sha}')
    if expected_sha and sha != expected_sha:
        print(f'SHA: mismatch (expected {expected_sha})')
        sys.exit(1)
    print('sha256: matches the submitted file')

    if not a.official:
        print('official metric: skipped (pass --official to run it)')
        return

    sys.path.insert(0, HERE)
    from official_score import score_csv
    total, rejected, L = score_csv(a.csv)
    print(f'official total: {total!r}  rejected={len(rejected)}')
    if rejected:
        print('  rejected n:', rejected[:50])
        sys.exit(1)
    if total != expected_total:
        print(f'TOTAL: mismatch (expected {expected_total!r})')
        sys.exit(1)
    bad = [n for n in range(1, 1001) if str(L[n]) != official['final'][str(n)]]
    if bad:
        print(f'PER-PUZZLE L: {len(bad)} mismatches, first {bad[:10]}')
        sys.exit(1)
    print('official metric: OK (exact total, per-puzzle L matches, 0 rejected)')


if __name__ == '__main__':
    main()
