#!/usr/bin/env python3
"""Rebuild the submitted CSV from the pinned baseline plus the selected layouts.

This is the *exact* reproduction path: it only needs files committed in this
repository, and it is byte-for-byte deterministic.

For every puzzle n we either keep the baseline layout or replace the whole
puzzle with the layout recorded in ``manifests/selections.json``.  Replacements
are whole puzzles only -- rows from different layouts are never mixed, because
the official metric certifies non-overlap for the submitted decimal text.

The layout text is written verbatim (never round-tripped through float64), so
exact-contact constructions keep the precision that the interval-arithmetic
overlap check needs.

Usage:
    python scripts/merge_final.py \
        --baseline data/baseline_v4.csv.gz \
        --selected data/selected_layouts.csv.gz \
        --selections manifests/selections.json \
        --out submission.csv
"""
import argparse
import csv
import gzip
import hashlib
import json
import os
import sys
from collections import defaultdict

HEADER = ['id', 'n', 'square_id', 'x', 'y', 'angle']


def open_text(path):
    if path.endswith('.gz'):
        return gzip.open(path, 'rt', newline='', encoding='utf-8')
    return open(path, 'r', newline='', encoding='utf-8')


def read_layouts(path):
    """Read a submission CSV into {n: [(square_id, x, y, angle), ...]}.

    Values are kept as strings; sorting by square_id makes the output
    independent of row order in the source file.
    """
    rows = defaultdict(list)
    with open_text(path) as f:
        reader = csv.DictReader(f)
        missing = set(HEADER) - set(reader.fieldnames or [])
        if missing:
            sys.exit(f'{path}: missing columns {sorted(missing)}')
        for row in reader:
            n = int(row['n'])
            rows[n].append((int(row['square_id']),
                            row['x'].strip(),
                            row['y'].strip(),
                            row['angle'].strip()))
    for n in rows:
        rows[n].sort()
    return rows


def layout_sha256(n, rows):
    """Canonical hash of one puzzle's layout text (same rule as the manifests)."""
    h = hashlib.sha256()
    for sid, x, y, a in rows:
        h.update(f'{n}\t{sid}\t{x}\t{y}\t{a}\n'.encode())
    return h.hexdigest()


def file_sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--baseline', default='data/baseline_v4.csv.gz')
    ap.add_argument('--selected', default='data/selected_layouts.csv.gz')
    ap.add_argument('--selections', default='manifests/selections.json')
    ap.add_argument('--out', default='submission.csv')
    ap.add_argument('--no-hash-check', action='store_true')
    a = ap.parse_args()

    meta = json.load(open(a.selections, encoding='utf-8'))
    expected = {e['n']: e for e in meta['replaced']}

    base = read_layouts(a.baseline)
    sel = read_layouts(a.selected)

    if set(sel) != set(expected):
        sys.exit(f'selected puzzles mismatch: csv={sorted(set(sel) ^ set(expected))}')
    for n in range(1, 1001):
        if len(base.get(n, [])) != n:
            sys.exit(f'baseline n={n}: {len(base.get(n, []))} rows, expected {n}')
    for n, rows in sel.items():
        if len(rows) != n:
            sys.exit(f'selected n={n}: {len(rows)} rows, expected {n}')
        want = expected[n]['layout_sha256']
        got = layout_sha256(n, rows)
        if got != want and not a.no_hash_check:
            sys.exit(f'layout hash mismatch for n={n}: {got} != {want}')

    tmp = a.out + '.tmp'
    written = 0
    with open(tmp, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(HEADER)
        rid = 0
        for n in range(1, 1001):
            for sid, x, y, ang in sel.get(n, base[n]):
                w.writerow([rid, n, sid, x, y, ang])
                rid += 1
                written += 1
    os.replace(tmp, a.out)

    gain = sum(e['contribution'] for e in expected.values())
    print(f'wrote {a.out}: rows={written} replaced={len(expected)}')
    print(f'expected official total = {meta["final_total"]!r} '
          f'(baseline {meta["baseline_total"]!r}, gain {gain:.15f})')
    if not a.no_hash_check:
        got = file_sha256(a.out)
        print(f'sha256 = {got}')
        if got != meta['expected_final_sha256']:
            sys.exit(f'sha256 mismatch: expected {meta["expected_final_sha256"]}')
        print('byte-identical to the submitted file: OK')


if __name__ == '__main__':
    main()
