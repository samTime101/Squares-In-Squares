#!/usr/bin/env python3
"""Re-extract the selected layouts from the public sources and verify them.

This closes the provenance loop: ``data/selected_layouts.csv.gz`` must be
reproducible from the fetched public files, using the rule recorded in
``manifests/selections.json``:

  * CSV sources: copy the decimal text verbatim (never round-trip float64).
  * binary npz sources: write repr(float64) and dilate about the origin by eps,
    which turns the source's float64 contacts into certified gaps.

Usage:
    python scripts/extract_from_sources.py --sources sources \
        --out build/selected_layouts.csv
"""
import argparse
import csv
import gzip
import hashlib
import json
import math
import os
import sys
from collections import defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
HEADER = ['id', 'n', 'square_id', 'x', 'y', 'angle']


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def layout_sha256(n, rows):
    h = hashlib.sha256()
    for sid, x, y, a in rows:
        h.update(f'{n}\t{sid}\t{x}\t{y}\t{a}\n'.encode())
    return h.hexdigest()


def read_source_layouts(path, key, ns, eps, fmt=None):
    """Return {n: [(sid, x_text, y_text, angle_text)]} for the requested ns."""
    out = {}
    if fmt == 'evand-input':
        # Evan Daniel's ``dilate_cert.py`` input: ``n side`` then ``x y angle_deg``.
        # Centres are already dilated; angles are degrees and are converted to the
        # radians the competition metric expects.  Coordinates keep their text.
        with open(path, encoding='utf-8') as f:
            lines = [line for line in f if line.strip()]
        n_hdr, _side = lines[0].split()
        n = int(n_hdr)
        if n not in ns:
            sys.exit(f'{path}: unexpected puzzle n={n}')
        body = lines[1:]
        if len(body) != n:
            sys.exit(f'{path}: n={n} has {len(body)} rows, expected {n}')
        rows = []
        for i, line in enumerate(body):
            parts = line.split()
            if len(parts) != 3:
                sys.exit(f'{path}:{i}: expected x y angle_deg, got {line!r}')
            x, y, angle_deg = parts
            rows.append((i, x, y, repr(math.radians(float(angle_deg)))))
        out[n] = rows
        return out
    if path.endswith('.npz'):
        z = np.load(path, allow_pickle=True)
        if key is None:
            key = f'n{ns[0]}'
        if key not in z:
            sys.exit(f'{path}: missing key {key}')
        n = int(key[1:]) if key.startswith('n') else None
        if n not in ns:
            sys.exit(f'{path}:{key}: unexpected puzzle')
        arr = z[key]
        if arr.shape != (n, 3):
            sys.exit(f'{path}:{key}: shape {arr.shape}, expected {(n, 3)}')
        out[n] = [(i,
                   repr(float(arr[i, 0]) * (1 + eps)),
                   repr(float(arr[i, 1]) * (1 + eps)),
                   repr(float(arr[i, 2])))
                  for i in range(n)]
        return out
    tmp = defaultdict(list)
    with open(path, encoding='utf-8', errors='replace', newline='') as f:
        reader = csv.DictReader(f)
        fields = {x.lower(): x for x in (reader.fieldnames or [])}
        if not {'n', 'x', 'y', 'angle'} <= set(fields):
            sys.exit(f'{path}: missing required columns, got {reader.fieldnames}')
        for row in reader:
            n = int(row[fields['n']])
            if n not in ns:
                continue
            sid = int(row[fields['square_id']]) if 'square_id' in fields else len(tmp[n])
            tmp[n].append((sid, row[fields['x']].strip(),
                           row[fields['y']].strip(), row[fields['angle']].strip()))
    for n in ns:
        if len(tmp[n]) != n:
            sys.exit(f'{path}: n={n} has {len(tmp[n])} rows, expected {n}')
        out[n] = sorted(tmp[n])
    return out


def write_layouts(out_path, layouts):
    if out_path.endswith('.gz'):
        f = gzip.open(out_path, 'wt', newline='', encoding='utf-8')
    else:
        f = open(out_path, 'w', newline='', encoding='utf-8')
    with f:
        w = csv.writer(f)
        w.writerow(HEADER)
        rid = 0
        for n in sorted(layouts):
            for sid, x, y, a in layouts[n]:
                w.writerow([rid, n, sid, x, y, a])
                rid += 1
    return rid


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--sources', default='sources')
    ap.add_argument('--out', default='build/selected_layouts.csv')
    ap.add_argument('--compare', default='data/selected_layouts.csv.gz')
    a = ap.parse_args()

    sources = json.load(open(os.path.join(ROOT, 'manifests', 'sources.json')))
    meta = json.load(open(os.path.join(ROOT, 'manifests', 'selections.json')))
    donors = {d['id']: d for d in sources['donors']}

    by_source = defaultdict(list)
    for e in meta['replaced']:
        by_source[e['source']].append(e)

    layouts = {}
    for src, entries in sorted(by_source.items()):
        file_path, _, npz_key = src.partition(':')
        matches = [d for d in donors if file_path.startswith(d + '/')]
        if len(matches) != 1:
            sys.exit(f'cannot map source {src!r} to a donor')
        donor = donors[matches[0]]
        path = os.path.join(a.sources, file_path)
        if not os.path.exists(path):
            sys.exit(f'missing {path}; run scripts/fetch_sources.py first')
        got = sha256_file(path)
        if got != donor['sha256']:
            sys.exit(f'{path}: sha256 {got} != pinned {donor["sha256"]}')
        ns = {e['n'] for e in entries}
        eps = entries[0].get('eps', 0.0)
        fmt = entries[0].get('format')
        part = read_source_layouts(path, npz_key or None, ns, eps, fmt)
        for e in entries:
            n = e['n']
            got = layout_sha256(n, part[n])
            if got != e['layout_sha256']:
                sys.exit(f'n={n}: layout hash {got} != pinned {e["layout_sha256"]}')
            layouts[n] = part[n]
        print(f'  {src}: {len(ns)} puzzles, hashes OK')

    os.makedirs(os.path.dirname(a.out) or '.', exist_ok=True)
    rid = write_layouts(a.out, layouts)
    print(f'wrote {a.out}: {rid} rows, {len(layouts)} puzzles')

    if a.compare and os.path.exists(a.compare):
        opener = gzip.open if a.compare.endswith('.gz') else open
        with opener(a.compare, 'rb') as f:
            want = f.read()
        with open(a.out, 'rb') as f:
            got = f.read()
        if got != want:
            sys.exit(f'extracted layouts differ byte-wise from {a.compare}')
        print(f'byte-identical to {a.compare}: OK')


if __name__ == '__main__':
    main()
