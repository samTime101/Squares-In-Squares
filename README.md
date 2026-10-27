# Squares in Squares — reproducible 22.2804775569

Reproducible pipeline and validated result for the Kaggle competition
**“Packing N Unit Squares into the Smallest Square”** (`squares-in-squares`).

| | official metric v17 |
|---|---:|
| **Submitted result** | **22.280477556880594** |
| Previous result (v1.6.0) | 22.280745610626540 |
| Previous baseline (v4) | 22.291400754537293 |
| Improvement vs v1.6 | **0.000268053746** |
| Improvement vs v4 | **0.010923197657** |
| Puzzles replaced | 76 of 1000 |
| Rows | 500,500 |
| Rejected puzzles | **0** |

Lower is better. The score is `sum_n(L_n / sqrt(n) - 1)` over `n = 1..1000`,
where `L_n` is the side of the smallest enclosing square measured by the
official metric from the submitted decimal text.

The submitted file:

- sha256 `7ab279653e6494643f129e9064b54c2426338bdc2b2cdc0575efc16784a3e7f8`
- committed (gzipped) as `data/submission_22.280477557.csv.gz`
- rebuilt byte-for-byte by `make reproduce`
- re-scored against metric v17 by `make verify`, with **0 rejected** puzzles

## Quick start

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt

make reproduce   # ~2 s, rebuilds submission.csv from pinned data
make verify      # ~90 s, structure + official metric v17
```

Expected final lines of `make verify`:

```
structure: OK (500,500 rows, 1000 puzzles, ids and decimal literals valid)
sha256: matches the submitted file
official total: 22.280477556880594  rejected=0
official metric: OK (exact total, per-puzzle L matches, 0 rejected)
```

To submit (this repository does not submit for you):

```bash
kaggle competitions submit -c squares-in-squares \
  -f submission.csv \
  -m "public v59/v17 + full fq sweep, official 22.2804775569, 0 rejected"
```

## What the metric enforces

For each `n`:

- exactly `n` rows with `square_id = 0..n-1`;
- `x`, `y`, `angle` as plain decimal literals, with arbitrary precision;
- no two unit squares overlap (certified with interval arithmetic on the
  decimal values);
- `L` is the larger of the bounding-box width and height, measured at high
  precision from those decimals.

An invalid, missing or overlapping puzzle is scored with the grid ceiling
`ceil(sqrt(n)) / sqrt(n) - 1`, which usually costs far more than any packing
gain. That is why validation is done per puzzle, with the real metric, before
anything is merged.

## Pipeline

```
public sources (pinned by sha256)
        │
        ├── baseline_v4.csv ........................ 22.291400754537293
        │       (924 puzzles kept unchanged)
        │
        ├── 14 layouts from best_current.csv   (CSV text, verbatim)
        ├── 3 layouts from kmmmvs v56           (CSV text, verbatim)
        ├── 10 layouts from amundsk inputs      (centres verbatim, deg→rad)
        ├── 3 layouts refined with fq           (binary64 text, whole puzzles, v1.3)
        ├── 2 layouts from kmmmvs v59 + alexchilton v17
        │                                       (CSV text, verbatim, v1.4)
        ├── 4 layouts refined with fq from v1.4 (binary64 text, whole puzzles, v1.5)
        ├── 3 layouts refined with fq from v1.5  (binary64 text, whole puzzles, v1.6)
        ├── 37 layouts refined with fq from v1.6 (binary64 text, whole puzzles, v1.7)
        │
             manifests/selections.json  (per-puzzle L, layout sha256)
                    │
             scripts/merge_final.py      (whole-puzzle replacement)
                    │
             submission.csv  ........... 22.280477556880594, 0 rejected
```

### 1. Baseline

`data/baseline_v4.csv.gz` is the public-input merge we started from. It was
leaderboard-confirmed at `22.291400754537293` and is included verbatim so the
result does not depend on live third-party files.

### 2. Candidate pool

`scripts/build_pool.py` scans a tree of public submissions and datasets
(340 CSV/NPZ/NPY files in the run that produced this result), measures each
layout’s bounding side in float64 and keeps the 40 best layouts per puzzle.
`manifests/pool.json` records that search index: 39,721 ranked entries across
1,000 puzzles. It is provenance for *where the candidates came from*; only the
17 donors named in `manifests/selections.json` are needed to reproduce the
submitted file.

### 3. Selection with the official metric

Float64 is only a ranking heuristic. The decision is made with the official
metric’s per-puzzle `L`:

- score the baseline and each candidate layout with metric v17;
- keep the candidate only if `L_baseline - L_candidate > 1e-6`;
- drop any puzzle the metric rejected;
- replace the **whole puzzle** — rows from two layouts are never spliced.

The first pass selected 53 puzzles. A later refresh of the `kmmmvs` portfolio
(v56) upgraded 11 of those layouts and added one new puzzle (`n = 501`). A scan
of public certificates then added eight puzzles from Amund Kristiansen’s CC0
packets and upgraded two existing replacements, for 62 total. `fq`
shrink/hop refinement added eight more puzzles and upgraded one existing
replacement, for 70 total. v1.4 then scanned the newer public portfolios
(kmmmvs v59, alexchilton v17) and about 5,600 exact-rational certificates from
Mishapolk, Couzo and Joost de Winter. The 14 CSV layouts that won were merged
whole; the certificate layouts added no improvement above the `1e-7` screen
once their half-angle column `t = tan(theta/2)` was converted correctly.
v1.5 ran evand’s `fq` kick and shrink/hop refiners on the 14 v1.4
layouts and kept the better of the two modes for 12 of them; the other two
(`n = 411, 590`) moved by only `~5e-9` and were discarded. v1.6 ran the
same two `fq` modes over **all 76** v1.5 replacement layouts and kept the three
that beat their current `L` by more than `1e-7`: `n = 797` (kick),
`n = 644, 260` (shrink). Finally, v1.7 ran both modes **with seeds 1 and 2** over
the same 76 and kept 37 more — most of the gain in this release. 40 of the 76 had
never been offered to the refiner at all before that sweep, and the ten largest
single-puzzle `L` improvements all come from that group.
`manifests/selections.json` stores the baseline and final `L` text, the
`1/sqrt(n)` contribution of each replacement, and a sha256 of the canonical
layout text.

### 4. Text-preserving merge

`scripts/merge_final.py` copies coordinate strings character-for-character
(CSV and amundsk text sources) and re-emits binary sources as 17-digit floats
dilated about the origin by `1e-12` (about a `3e-11` gap at `L ≈ 30`). Amundsk
angles are given in degrees, so they are converted once with
`repr(math.radians(angle_deg))` for the metric’s radian convention. The merge
verifies every layout hash and the final file sha256.

### 5. Validation

`scripts/verify_submission.py` checks the structural rules first, then runs
metric v17 and requires the **exact** expected total, matching per-puzzle `L`
text, and zero rejected puzzles.

## Why the decimal text is never round-tripped through float64

The metric certifies non-overlap with interval arithmetic on the submitted
decimal strings. Many exact constructions have contacts that are exact only at
20–50 decimal digits. Rewriting those numbers through a float64 (`float()` then
`repr`) truncates them and can turn a certified contact into a ~`1e-15`
overlap — and one overlap rejects the entire puzzle.

This was observed, not theorised: an otherwise identical all-float64 merge was
rejected on `n = 5, 29, 911` in an official spot check (and `n = 648` in an
all-puzzle variant). The fix is to keep the source text verbatim, which is what
this repository does. Binary `.npz`/`.npy` sources contain no text, so they are
dilated by `1e-12` instead; the cost is negligible (`~1e-12 * L / sqrt(n)`), and
it converts their float64 contacts into gaps the interval check can certify.

## Result anatomy

The gain is concentrated in a few puzzles:

| n | ΔL | contribution `ΔL/sqrt(n)` | cumulative |
|---:|---:|---:|---:|
| 335 | 0.019180216 | 0.001047927 | 0.001047927 |
| 373 | 0.019366643 | 0.001002767 | 0.002050694 |
| 412 | 0.019180216 | 0.000944941 | 0.002995635 |
| 454 | 0.019407216 | 0.000910826 | 0.003906461 |
| 683 | 0.014392495 | 0.000550713 | 0.004457174 |
| 737 | 0.014393618 | 0.000530196 | 0.004987370 |
| 792 | 0.014375968 | 0.000510828 | 0.005498198 |
| 736 | 0.013554678 | 0.000499632 | 0.005997830 |
| 334 | 0.006170950 | 0.000337659 | 0.006335489 |
| 915 | 0.007954209 | 0.000262958 | 0.006598447 |

The top 10 contribute `0.006598447` of the `0.010923198` total (60.4%). Four of
them (`683, 737, 736, 915`) were tightened again by the v1.7 sweep. The full
76-row breakdown is in `manifests/selections.json` and `CHANGELOG.md`.

Source attribution of the 76 replacements:

- 14 from `best_current.csv` in
  [`alexchilton/squares-in-squares-starter-kit`](https://www.kaggle.com/datasets/alexchilton/squares-in-squares-starter-kit)
  (dataset v16, sha256 `a8812653…`), itself a credited merge of public layouts;
- 3 from `submission.csv` in
  [`kmmmvs/squares-in-squares-best-packings`](https://www.kaggle.com/datasets/kmmmvs/squares-in-squares-best-packings)
  (dataset v56, sha256 `6663fbbd…`);
- 10 from Amund Kristiansen’s CC0 input packings in the
  [`jlevy/squares` issues #798 and #819](https://github.com/jlevy/squares/issues/798)
  (sha256 pinned per file in `manifests/sources.json`);
- 3 refined here with evand’s MIT-licensed
  [`square-packing`](https://github.com/evand/square-packing) `fq` solver,
  stored whole in `data/fq_v13_refinement.csv` (CC0);
- 2 from the v1.4 public refresh that survived the fq passes:
  [`kmmmvs` v59](https://www.kaggle.com/datasets/kmmmvs/squares-in-squares-best-packings)
  and
  [`alexchilton` v17](https://www.kaggle.com/datasets/alexchilton/squares-in-squares-starter-kit),
  copied verbatim into `data/v14_public_refresh.csv`;
- 4 refined here in v1.5 with `fq` kick/shrink from the v1.4 layouts, stored
  whole in `data/fq_v15_refinement.csv` (CC0);
- 3 refined here in v1.6 with a second `fq` sweep from the v1.5 layouts, stored
  whole in `data/fq_v16_refinement.csv` (CC0);
- 37 refined here in v1.7 with a full sweep of all 76 replacement layouts, stored
  whole in `data/fq_v17_refinement.csv` (CC0).

The four `fq` passes now supply `0.004682189`, or 42.9%, of the `0.010923198`
total: `0.000022439` from v1.3, `0.000550494` from v1.5, `0.000616235` from v1.6
and `0.003493020` from v1.7. Each pass refines layouts an earlier pass had
produced, so only the marginal gain counts — `0.000162465` for v1.5,
`0.000014367` for v1.6 and `0.000268054` for v1.7. `n = 923` (previously from
chaydavs) is now an `fq` layout too, so that donor is no longer selected and was
dropped from `manifests/sources.json`; it is still credited in `THIRD_PARTY.md`.

## Repository layout

```
README.md                       this file
CHANGELOG.md                    every score jump, including rejected candidates
THIRD_PARTY.md                  source-by-source credits and licenses
LICENSE                         MIT for our code; data keeps its upstream terms

data/
  baseline_v4.csv.gz            pinned input, 22.291400754537293
  selected_layouts.csv.gz       49,850 rows: the 76 replacement puzzles
  fq_v13_refinement.csv         refined source layouts for the 3 v1.3 puzzles
  v14_public_refresh.csv        the 2 v1.4 layouts not superseded by fq
  fq_v15_refinement.csv         4 layouts still from the v1.5 pass
  fq_v16_refinement.csv         3 layouts refined in v1.6 (second fq sweep)
  fq_v17_refinement.csv         37 layouts refined in v1.7 (full 76-layout sweep)
  submission_22.280477557.csv.gz  the validated result (v1.7.0)
  submission_22.280745611.csv.gz  previous validated result (v1.6.0)
  submission_22.280759977.csv.gz  previous validated result (v1.5.0)
  submission_22.280922442.csv.gz  previous validated result (v1.4.0)
  submission_22.282992470.csv.gz  previous validated result (v1.3.0)
  submission_22.283065862.csv.gz  previous validated result (v1.2.0)
  submission_22.283869565.csv.gz  previous validated result (v1.1.0)
  submission_22.284015964.csv.gz  earlier validated result (v1.0.0)
  SHA256SUMS

manifests/
  sources.json                  pinned source URLs, versions, sha256
  selections.json               per-puzzle replacement decisions and L text
  official_L.json               official metric L for baseline and result
  pool.json                     search-space index (provenance)

metric/
  metric.py                     official metric v17, verbatim
  README.md                     source and pinned hash

scripts/
  merge_final.py                exact rebuild (default path)
  verify_submission.py          structure + official metric checks
  official_score.py             official metric wrapper
  fetch_sources.py              download and hash-check the public sources
  extract_from_sources.py       re-derive selected layouts from public sources
  build_pool.py                 rebuild the candidate index
  score_csvs.py                 fast float64 screen (not the official metric)
```

## Reproducibility levels

**Exact (offline, default).** `make reproduce` uses only committed data. It is
byte-identical to the submitted file, verified by sha256.

**From public sources (network).** `make from-sources` downloads all 17 donors
at their pinned versions, verifies their sha256, re-extracts the 76 layouts,
checks every layout hash against `manifests/selections.json`, and confirms the
extracted file is byte-identical to `data/selected_layouts.csv.gz`.

**Search-space rebuild.** `python scripts/build_pool.py --sources sources`
rescans a sources tree and rebuilds a candidate index. This is how new
candidates are found; it is not needed to reproduce the submitted number.

Upstream Kaggle datasets change over time. The pinned URLs and sha256 hashes
make any change fail loudly instead of silently changing the result.

## Rules and legitimacy

- All inputs are public Kaggle datasets/notebooks or public GitHub repositories;
  credits and licenses are in `THIRD_PARTY.md`.
- No private, leaked or other-team submission is used. No competitor submission
  is copied whole; the result is a per-puzzle selection with its own validation
  and merge code.
- No overlap exploit, no angle-wrapping trick, no metric special-casing. Every
  puzzle is a genuine non-overlapping packing:
  - 500,500 structural rows verified;
  - interval-arithmetic non-overlap certified by the official metric;
  - 0 rejected puzzles.
- Only whole puzzles are replaced. Row-level splicing is what breaks certified
  exact contacts, so it is not done.
- Submission limits (10/day, one account, public external data only) are
  respected; this repo never submits automatically.

## Limitations

- This is a recombination of public layouts plus rigorous selection and
  validation, not a new geometric construction. 924 of 1,000 puzzles are
  unchanged from the baseline.
- The gain is small (`0.01092`) because the public pool is mature; the remaining
  legitimate gap to the top of the leaderboard needs new constructions, not more
  merging.
- Some public sources used while searching are not needed for the result and are
  not redistributed here. `manifests/pool.json` references them for provenance
  only.

See `CHANGELOG.md` for the full improvement history, including candidates that
were rejected and why.
