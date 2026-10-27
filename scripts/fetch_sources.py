#!/usr/bin/env python3
"""Download the public sources that the submitted layouts were selected from.

Sources are pinned by sha256 in ``manifests/sources.json``.  Kaggle datasets
are public and need no credentials; if Kaggle rate-limits anonymous downloads,
authenticate with the Kaggle CLI (``kaggle datasets download ...``) or set up
``~/.kaggle/kaggle.json``.

Usage:
    python scripts/fetch_sources.py [--dest sources]
"""
import argparse
import hashlib
import io
import json
import os
import sys
import urllib.request
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def download(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'squares-repro/1.0'})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dest', default='sources')
    a = ap.parse_args()
    meta = json.load(open(os.path.join(ROOT, 'manifests', 'sources.json')))

    for donor in meta['donors']:
        out_dir = os.path.join(a.dest, donor['id'])
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, donor['file'])
        print(f"fetching {donor['id']} ...")
        if donor['kind'] == 'kaggle-dataset':
            blob = download(donor['url'])
            with zipfile.ZipFile(io.BytesIO(blob)) as z:
                names = [n for n in z.namelist() if n.endswith('/' + donor['file']) or n == donor['file']]
                if not names:
                    sys.exit(f"{donor['file']} not found in dataset zip {z.namelist()[:10]}")
                data = z.read(names[0])
        elif donor['kind'] == 'github':
            url = (f"{donor['url'].replace('https://github.com/', 'https://raw.githubusercontent.com/')}"
                   f"/{donor['commit']}/{donor['file']}")
            data = download(url)
        elif donor['kind'] == 'url':
            data = download(donor['url'])
        elif donor['kind'] == 'repo-file':
            src_path = os.path.join(ROOT, donor['path'])
            if not os.path.exists(src_path):
                sys.exit(f"missing committed source {src_path}")
            with open(src_path, 'rb') as f:
                data = f.read()
        else:
            sys.exit(f"unknown source kind {donor['kind']}")
        got = sha256_bytes(data)
        if got != donor['sha256']:
            sys.exit(f"sha256 mismatch for {donor['id']}: {got} != {donor['sha256']}")
        os.makedirs(os.path.dirname(out_path) or '.', exist_ok=True)
        with open(out_path, 'wb') as f:
            f.write(data)
        print(f"  OK {out_path}  sha256={got}")

    print('\nsources verified against manifests/sources.json')


if __name__ == '__main__':
    main()
