# Third-party sources, credits and licenses

This repository’s code and documentation are MIT (see `LICENSE`). **The packing
coordinates are not our original geometry** unless stated otherwise: they come
from public sources, are selected per puzzle, and remain subject to their
upstream terms. This file records every source that matters, with the pinned
version used.

The competition permits public external data and public notebooks. All sources
below are public. No private, leaked or other-team submission is used.

## Sources needed to reproduce the submitted file

### 1. `best_current.csv` — 40 of the 62 replacements

- Dataset: <https://www.kaggle.com/datasets/alexchilton/squares-in-squares-starter-kit>
- Version used: **v16** (2026-10-27)
- File: `best_current.csv`
- sha256: `a8812653f80c15b641659b19181e12b425f064fbce23d8b0c4d236b512e56789`
- License: **Other (specified in the dataset description)**. The dataset
  description says it is code and data for the notebook *“Squares 101: the
  Starter Kit”*; the notebook code is released CC0. The CSV is a merge of public
  outputs, credited there to **kmmmvs, aqibrazadev, kirilltym, avazaku,
  seshurajup, prvsiyan, lightningv08, malyshevdanil** and others.
- We copy the decimal coordinate text verbatim; we do not relicense it.

### 2. `submission.csv` — 11 of the 62 replacements

- Dataset: <https://www.kaggle.com/datasets/kmmmvs/squares-in-squares-best-packings>
- Version used: **v56** (2026-10-27 05:57)
- File: `submission.csv`
- sha256: `6663fbbd3b6fc0514ac2f495476a2dcb726d02fc83471b42e9ee875718b1da71`
- License: **Other (specified in the dataset description)**
- Credit: **kmmmvs**, *Squares in Squares: validated portfolio*. The dataset
  description explicitly asks users to replace whole `n`-square groups and never
  mix individual rows; this repository follows that rule.
- Eleven puzzles (`n = 405, 446, 501, 582, 736, 791, 792, 848, 849, 908, 969`).

### 3. `portfolio_v2lp.npz` — 1 replacement (`n = 923`)

- Repository: <https://github.com/chaydavs/squares-in-squares>
- Commit: `ddb32bed3f3f1d34c2ab0067684504a4677bc509`
- File: `data/portfolio_v2lp.npz`
- sha256: `d50f301434f4a757ad01ebcaee0c3c219408acd6c3fa124873ae7eb50bd0f383`
- License: **MIT**
- Credit: chaydavs, *squares-in-squares* (GitHub).

### 4. Amund Kristiansen’s input packings — 10 of the 62 replacements

- Packets: [jlevy/squares issue #798](https://github.com/jlevy/squares/issues/798)
  and [issue #819](https://github.com/jlevy/squares/issues/819), retained from
  the gists `amundsk/e4df936fb09c68446598d4c8309d0166` (revision
  `c9be7b70e2220c2eccb2c5ea746094bc85dda405`) and
  `amundsk/18ada41ec384b6ff2c96f58b7ce7d1a6` (revision
  `f916f69f0ae570935991440712a08ad930469da3`).
- Files: `s{N}_amund.input.txt` for `n = 334, 343, 344, 376, 377, 379, 382,
  458, 502, 504`; URLs and per-file sha256 are pinned in
  `manifests/sources.json`.
- License: **CC0 1.0**. The author dedicated every certificate, input packing
  and README in both gists to the public domain.
- Credit: **Amund Kristiansen (GitHub @amundsk)**, whose packet READMEs also
  credit Claude/Anthropic and Evan Daniel’s open-source search engine.
- Format: the first line is `n side`, then one `x y angle_deg` triple per
  square; centres are binary64 values already dilated by `1e-12`. We copy the
  centre text verbatim and convert the degrees to radians once, in decimal.

### 5. Baseline `data/baseline_v4.csv.gz` — 938 of the 1,000 puzzles

- A public-input merge assembled before this repository, leaderboard-confirmed
  at `22.291400754537293`.
- sha256: `d81838f35a4aeefb30fed53e044305f963a096ac678017fb94a7e75bdc427d49`
- It is included unchanged so the result does not depend on live third-party
  files. Its layouts come from the public sources in the next section; no new
  license is asserted over them.

## Official metric

- `metric/metric.py` is the competition’s **official metric v17**, copied
  verbatim.
- Published by Kaggle: <https://www.kaggle.com/code/metric/squares-in-squares>
- Copy taken from the public mirror
  <https://github.com/tiagocabo/kaggle-squares-in-squares>
  at commit `2b187d4cea4ec217825ebb0fb6adb28ab0c7ad3c`.
- sha256: `312458227c78f56bd5e2eec3dc5fbb8787989422bbf72ce66c3c290048e89733`
- This file is not our work and is included only for exact verification.

The `alexchilton` starter kit also ships a copy of the metric. Its copy differs
from the mirror by sha256 (`1f5c66bd…`). The mirror version is the one used for
every number in this repository, and its output matches the leaderboard score of
the baseline exactly.

## Search-space sources (credited, not required to rebuild the result)

These were scanned while building `manifests/pool.json`. They are **not**
redistributed here unless a chosen layout is one of the 62 rows in
`data/selected_layouts.csv.gz`.

### Kaggle datasets

- `alexchilton/squares-in-squares-starter-kit` — includes formulas and
  coordinate data from Couzo (MIT), evand/square-packing (MIT, `vendor/evand-regularize`),
  David Ellsworth’s 45° enumerator (`enum45.txt`, from
  `Davidebyzero/packing_squares_in_squares__tools`), and `gobel.py`.
- `kmmmvs/squares-in-squares-best-packings` — repeatedly updated best packings.
- `cdeotte/squares-in-squares-22-315-data` — public 22.315 data.
- `dariushafshar/squares-in-squares-certified-packings` — certified packings.
- `skarin/squares-in-squares-certified-santa-guide` — public guide/candidates.
- `octaviograu/squares-certified-blend-inputs` — a snapshot of public notebook
  submissions, including `aqibrazadev--…-v16`, `kmmmvs--…-v38`,
  `malyshevdanil--…-v25/v26`, `alexchilton--…-v14`, `prvsiyan--auto-updater-v26`,
  `nilanjansaha123--…-v9/v2`, `kirilltym--…-v26`, `lightningv08` separator and
  projected outputs.
- `prvsiyan/a-square-deal-frozen-public-inputs` — frozen public inputs.
- `lightningv08/squares-cuda-separator-experiment` and
  `lightningv08/squares-in-squares-layout-atlas` — separator/projected layouts.
- `arvindnandigam/22-2997105459-squares-in-squares` — public submission.

### GitHub repositories

- <https://github.com/chaydavs/squares-in-squares> — **MIT**, result-critical
  donor (`portfolio_v2lp.npz`).
- <https://github.com/bestbryant/claude_code_squaresinsquares> — per-puzzle
  `.npy` solutions (scanned; not used in the final 62).
- <https://github.com/sosudo/squares_in_squares> — public solver outputs
  (scanned).
- <https://github.com/jlevy/squares> — **MIT for code, CC BY 4.0 for data and
  docs**, attributed as “Joshua Levy, the squares project
  (https://github.com/jlevy/squares)”. Result-critical donor for the Amund
  Kristiansen packets in section 4; also used during exploration (exact witness
  files `packing/witnesses/known-best/n-*.yaml`). Third-party material inside
  it (notably David Ellsworth’s catalogue in `vendor/evand-regularize/`)
  remains under its owner’s terms.
- <https://github.com/tiagocabo/kaggle-squares-in-squares> — public mirror of the
  official metric used for verification.

### Per-puzzle leaderboard data

`work/dl/per_puzzle_data.json` (not committed) is a public scrape of
per-puzzle leaderboard bests. It is **not** used for selection because it is
stale and polluted by the overlap/angle exploit; see `CHANGELOG.md`.

## Attribution text

If you reuse `data/selected_layouts.csv.gz` or
`data/submission_22.283065862.csv.gz`, please credit at least:

> Layouts selected from public packings by alexchilton’s *Squares 101* starter
> kit (dataset v16), which credits kmmmvs, aqibrazadev, kirilltym, avazaku,
> seshurajup, prvsiyan, lightningv08, malyshevdanil and others; eleven layouts
> from kmmmvs’s *validated portfolio* (dataset v56); one layout from
> chaydavs/squares-in-squares (MIT); ten input packings by Amund Kristiansen
> (CC0, via jlevy/squares issues #798 and #819); baseline from the public
> squares-in-squares community. Official metric v17 by Kaggle.

If an upstream author asks for a layout to be removed, replace that puzzle from
`manifests/selections.json` and re-run `make verify`.
