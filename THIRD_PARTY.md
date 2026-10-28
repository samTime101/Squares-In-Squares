# Third-party sources, credits and licenses

This repository’s code and documentation are MIT (see `LICENSE`). **The packing
coordinates are not our original geometry** unless stated otherwise: they come
from public sources, are selected per puzzle, and remain subject to their
upstream terms. This file records every source that matters, with the pinned
version used.

The competition permits public external data and public notebooks. All sources
below are public. No private, leaked or other-team submission is used.

## Sources needed to reproduce the submitted file

### 1. `best_current.csv` (v18) — 160 of the 221 replacements

- Dataset: <https://www.kaggle.com/datasets/alexchilton/squares-in-squares-starter-kit>
- Version used: **v18** (2026-10-28 03:18 UTC)
- File: `best_current.csv`
- sha256: `c26e41f49a62cc2010022262ae9505c6f8e8180765ab015b6cfe847d6a4bf5ba`
- License: **Other (specified in the dataset description)**. The dataset
  description says it is code and data for the notebook *“Squares 101: the
  Starter Kit”*; the notebook code is released CC0. The CSV is a merge of public
  outputs, credited there to **kmmmvs, aqibrazadev, kirilltym, avazaku,
  seshurajup, prvsiyan, lightningv08, malyshevdanil, Couzo** and others.
- File: `data/alex18_refresh.csv` (sha256
  `538fe5888387f92367e39baba17eb45096751c6c49eb43aa34ff0d2e706f972d`), generated
  by this project (CC0 selection) by copying the **183** winning whole puzzles
  verbatim from v18. These are 139 puzzles new to the result plus 44 upgrades of
  existing replacements (31 of those had come from earlier `fq` passes, and 13
  from other public donors).
- Thirteen of the 196 v18 layouts that beat the v1.5 result are now superseded
  by the v1.5–v1.7 `fq` refinements and are not used. Seven more are refined
  further by the v1.10 `fq` pass (section 11), two by the v1.11 fault-line DP
  pass (section 12), and twenty are replaced by busyaprime v3 (section 13),
  leaving 160 of the 183 stored layouts selected.
- We copy the decimal coordinate text verbatim; we do not relicense it.

### 2. `best_current.csv` (v16) — 10 of the 221 replacements

- Dataset and license: as in section 1.
- Version used: **v16** (2026-10-27)
- File: `best_current.csv`
- sha256: `a8812653f80c15b641659b19181e12b425f064fbce23d8b0c4d236b512e56789`
- Puzzles still selected: `n = 232, 335, 372, 373, 412, 453, 454, 689, 696,
  751`. Four more that v1.7 still used (`n = 547, 697, 742, 798`) were
  superseded by the v18 portfolio in v1.8.
- We copy the decimal coordinate text verbatim; we do not relicense it.

### 3. `submission.csv` (kmmmvs v56) — 0 replacements (all superseded in v1.8)

- Dataset: <https://www.kaggle.com/datasets/kmmmvs/squares-in-squares-best-packings>
- Version used while searching: **v56** (2026-10-27 05:57)
- File: `submission.csv`
- sha256: `6663fbbd3b6fc0514ac2f495476a2dcb726d02fc83471b42e9ee875718b1da71`
- License: **Other (specified in the dataset description)**
- Credit: **kmmmvs**, *Squares in Squares: validated portfolio*. The dataset
  description explicitly asks users to replace whole `n`-square groups and never
  mix individual rows; this repository follows that rule.
- The last three selected layouts (`n = 849, 908, 969`) were superseded by the
  v18 refresh, so the donor is no longer fetched; it remains credited here.

### 4. `portfolio_v2lp.npz` — 0 replacements (`n = 923`, superseded in v1.7)

- Repository: <https://github.com/chaydavs/squares-in-squares>
- Commit: `ddb32bed3f3f1d34c2ab0067684504a4677bc509`
- File: `data/portfolio_v2lp.npz`
- sha256: `d50f301434f4a757ad01ebcaee0c3c219408acd6c3fa124873ae7eb50bd0f383`
- License: **MIT**
- Credit: chaydavs, *squares-in-squares* (GitHub).

### 5. Amund Kristiansen’s input packings — 4 of the 221 replacements

- Packets: [jlevy/squares issue #798](https://github.com/jlevy/squares/issues/798)
  and [issue #819](https://github.com/jlevy/squares/issues/819), retained from
  the gists `amundsk/e4df936fb09c68446598d4c8309d0166` (revision
  `c9be7b70e2220c2eccb2c5ea746094bc85dda405`) and
  `amundsk/18ada41ec384b6ff2c96f58b7ce7d1a6` (revision
  `f916f69f0ae570935991440712a08ad930469da3`).
- Remaining puzzles: `n = 334, 344, 377, 382`; URLs and per-file sha256 are
  pinned in `manifests/sources.json`. The other six layouts were superseded by
  the v18 refresh in v1.8.
- License: **CC0 1.0**. The author dedicated every certificate, input packing
  and README in both gists to the public domain.
- Credit: **Amund Kristiansen (GitHub @amundsk)**, whose packet READMEs also
  credit Claude/Anthropic and Evan Daniel’s open-source search engine.
- Format: the first line is `n side`, then one `x y angle_deg` triple per
  square; centres are binary64 values already dilated by `1e-12`. We copy the
  centre text verbatim and convert the degrees to radians once, in decimal.

### 6. `fq` refinements (v1.3) — 1 of the 221 replacements

- Solver: <https://github.com/evand/square-packing> (`search/packer/src/fq.rs`),
  **MIT**.
- File: `data/fq_v13_refinement.csv`, generated by this project (CC0) by running
  `fq quench` from the v1.2 layouts with a small kick or a shrink/hop
  continuation; sha256 pinned in `manifests/sources.json`.
- Remaining puzzle: `n = 996`; the rest were superseded by later refinements or
  the v18 refresh.
- The output coordinates are the solver’s binary64 values written with
  `repr(float)`. Every replaced puzzle is stored whole; the official metric
  certifies the decimal text with 0 rejections.

### 7. v1.4 public refresh — 2 of the 221 replacements

- Datasets:
  <https://www.kaggle.com/datasets/kmmmvs/squares-in-squares-best-packings>
  **v59** (`submission.csv`) and
  <https://www.kaggle.com/datasets/alexchilton/squares-in-squares-starter-kit>
  **v17** (`best_current.csv`).
- File: `data/v14_public_refresh.csv`, generated by this project (CC0) by
  selecting the 14 winning whole puzzles from those two public CSVs and copying
  their decimal text verbatim; sha256 pinned in `manifests/sources.json`.
- Remaining puzzles: `n = 411, 590`. The other 12 were refined in v1.5 and have
  since been superseded by later `fq` or v18 layouts.
- Licenses: **Other (specified in the dataset descriptions)**. Both datasets are
  credited merges of public outputs. `alexchilton` credits **kmmmvs,
  aqibrazadev, kirilltym, avazaku, seshurajup, prvsiyan, lightningv08,
  malyshevdanil** and others; `kmmmvs` explicitly asks users to replace whole
  `n`-square groups, which this repository does.
- We copy the decimal coordinate text verbatim; we do not relicense it.

### 8. `fq` refinements (v1.5) — 1 of the 221 replacements

- Solver: <https://github.com/evand/square-packing> (`search/packer/src/fq.rs`),
  **MIT**.
- File: `data/fq_v15_refinement.csv`, generated by this project (CC0) by
  running `fq quench` in kick and shrink/hop modes from the v1.4 layouts and
  keeping the better mode per puzzle; sha256 pinned in
  `manifests/sources.json`.
- Remaining puzzle: `n = 792`; the other three were superseded in v1.8.
- Output is `repr(float)` binary64 text, one whole puzzle at a time; the
  official metric certifies the decimal text with 0 rejections.

### 9. `fq` refinements (v1.6) — 2 of the 221 replacements

- Solver: <https://github.com/evand/square-packing> (`search/packer/src/fq.rs`),
  **MIT**.
- File: `data/fq_v16_refinement.csv`, generated by this project (CC0) by running
  `fq quench` in kick and shrink/hop modes from the v1.5 layouts and keeping the
  better mode per puzzle; sha256 pinned in `manifests/sources.json`.
- Remaining puzzles: `n = 260, 797` (shrink and kick respectively); `n = 644`
  was superseded by the v18 refresh in v1.8.
- Output is `repr(float)` binary64 text, one whole puzzle at a time; the
  official metric certifies the decimal text with 0 rejections.

### 10. `fq` refinements (v1.7) — 12 of the 221 replacements

- Solver: <https://github.com/evand/square-packing> (`search/packer/src/fq.rs`),
  **MIT**.
- File: `data/fq_v17_refinement.csv`, generated by this project (CC0) by running
  `fq quench` in kick and shrink/hop modes, with seeds 1 and 2, from the v1.6
  layouts of **all 76 replacement puzzles** (304 runs); sha256 pinned in
  `manifests/sources.json`.
- Remaining puzzles: `n = 405, 446, 582, 682, 737, 755, 791, 848, 934, 976,
  977, 980`. The other 25 were superseded by the v18 refresh in v1.8.
- Output is `repr(float)` binary64 text, one whole puzzle at a time; the
  official metric certifies the decimal text with 0 rejections.

### 11. `fq` refinements (v1.10) — 7 of the 221 replacements

- Solver: <https://github.com/evand/square-packing> (`search/packer/src/fq.rs`),
  **MIT**.
- File: `data/fq_v20_refinement.csv`, generated by this project (CC0) by running
  `fq quench --loosen 1.02 --shrink --hops 8 --hop-sigma 0.01 --seed 1` (plus a
  kick run for `n = 704`) on the v1.8 layouts; sha256
  `ad79a03859bc1ff2e89e07ebb87cfb474bf5cb6306441dadcb09f41afbd7558c`, pinned in
  `manifests/sources.json`.
- Puzzles: `n = 370, 456, 547, 602, 643, 704, 744` (4,066 rows).
- Output is `repr(float)` binary64 text, one whole puzzle at a time; the
  official metric certifies the decimal text with 0 rejections.

### 12. Fault-line DP (v1.11) — 1 of the 221 replacements

- Solver: `fault_dp.py` in
  <https://www.kaggle.com/datasets/alexchilton/squares-in-squares-starter-kit>
  (the same public project as the v18 portfolio), released **CC0**.
- File: `data/fault_dp_v21.csv`, generated by this project (CC0) by extending
  the fault-line dynamic program over every band for `50 ≤ n ≤ 1000`, seeded
  with the cached gadget portfolio; sha256
  `0586a32726a3799e3122f9935821f21c2332eb8f8d6ce568262f3c243aa4671c`, pinned in
  `manifests/sources.json`.
- Puzzles: `n = 856` (856 rows); it replaces an alexchilton v18 layout whole.
  The v1.11 `n = 917` layout was superseded by busyaprime v3 in v1.12. No
  upstream rows are spliced.
- Output is plain decimal text, one whole puzzle at a time; the official metric
  certifies the decimal text with 0 rejections.

### 13. busyaprime v3 — 20 of the 221 replacements

- Dataset: <https://www.kaggle.com/datasets/busyaprime/squares-in-squares-fq-quenched-packings>
- Version used: **v3** (2026-10-28 10:14 UTC)
- Files: `packings.csv` and `puzzles.csv`
- License: **CC BY 4.0**
- Credit: **busyaprime**, *33 | Squares in Squares FQ-Quenched Packings*. The
  dataset description credits the public starting packings to Malyshev Danil,
  ntumlnoob, Nilanjan Saha, alex chilton, kirilltym and others; the quench
  engine is Evan Daniel’s `fq` (MIT); the contact polish is kirilltym’s,
  adapted from lightningv08 (Apache 2.0).
- File: `data/busyaprime_v3.csv`, generated by this project (selection only) by
  copying **20** winning whole puzzles verbatim from v3; sha256
  `9fde168ae25be71b9975fbc08673c5ef91763b6ddeefdcf216425cf485ef1369`, pinned in
  `manifests/sources.json`. Puzzles: `n = 421, 546, 645, 648, 699, 750, 752,
  760, 808, 857, 858, 866, 867, 917, 925, 927, 933, 988, 992, 997` (16,156
  rows).
- We copy the decimal coordinate text verbatim and do not relicense it; the
  whole-puzzle replacements are redistributed under CC BY 4.0 with the credit
  above.
- Output is plain decimal text, one whole puzzle at a time; the official metric
  certifies the decimal text with 0 rejections.

### 14. `franciscouzo/square-packing` — 1 of the 221 replacements

- Repository: <https://github.com/franciscouzo/square-packing>
- Commit: `3a4d95c72083da3c3fd5acc4b1d0e94479c5422d` (2026-10-27 19:42 UTC)
- File: `n130.txt`; certificate metadata `certificates/n130.json`
- Rational side: `466915711841738962256077475351530705109199164124122993/39228601764570445403995003040207131754000000000000000`
  (`L = 11.902430645986529`), kind `verified source certificate`
- License: **no explicit project license file** in the repository; the packing is
  public GitHub data and is used with attribution. The verifier it ships is MIT
  (Evan Daniel).
- Credit: **Francisco Couzo** (square-packing live search), refining the packing
  of **PingYou Ltd (BuddenPing)**; earlier construction credit **Nate
  Chaoweeraprasit (itsnaka)** and the `jlevy/squares` project.
- Stored whole and verbatim in `data/couzo_n130.csv` (sha256
  `4ff487eddc128eeb57c15df49d76404e22941e46477c0f5c34237c6779c80f4f`); no row
  splicing.

### 15. Baseline `data/baseline_v4.csv.gz` — 779 of the 1,000 puzzles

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
redistributed here unless a chosen layout is one of the 216 rows in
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
  `.npy` solutions (scanned; not used in the final 76).
- <https://github.com/sosudo/squares_in_squares> — public solver outputs
  (scanned).
- <https://github.com/Mishapolk/square-packing-records> — **MIT**, exact
  rational certificates with `t = tan(theta/2)` (531 certificates for
  `n ≤ 1000` scanned; no layout beat the submitted packing by more than `1e-7`).
- <https://github.com/franciscouzo/square-packing> — exact certificates
  (`certificates/best` and `certificates/parents`, plus live-search records).
  The **`n = 130`** record in commit `3a4d95c` is used in v1.9 (section 14);
  every other layout scanned added no win above `1e-7`.
- <https://github.com/JoostdeWinter/joostdewinter.github.io> — public
  certificates for 11 puzzles with `n ≤ 1000` (scanned; no wins).
- <https://github.com/jlevy/squares> — **MIT for code, CC BY 4.0 for data and
  docs**, attributed as “Joshua Levy, the squares project
  (https://github.com/jlevy/squares)”. Result-critical donor for the Amund
  Kristiansen packets in section 5; also used during exploration (exact witness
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
`data/submission_22.264132870.csv.gz`, please credit at least:

> Layouts selected from public packings by alexchilton’s *Squares 101* starter
> kit (**dataset v18**, 2026-10-28), which credits kmmmvs, aqibrazadev,
> kirilltym, avazaku, seshurajup, prvsiyan, lightningv08, malyshevdanil, Couzo
> and others; twenty layouts from **busyaprime’s** *33 | Squares in Squares
> FQ-Quenched Packings* v3 (CC BY 4.0), built with Evan Daniel’s fq and public
> starting packings credited there; one layout replaced whole by the CC0
> fault-line dynamic program from the alexchilton project (`n = 856`); one
> layout by Francisco Couzo’s square-packing live search (refining PingYou Ltd /
> BuddenPing, with earlier credit to Nate Chaoweeraprasit / itsnaka); ten
> layouts from the same kit’s v16 `best_current.csv`; four input packings by
> Amund Kristiansen (CC0, via jlevy/squares issues #798 and #819); two layouts
> from the v1.4 refresh of kmmmvs v59 and alexchilton v17; and 23 layouts refined
> with evand’s fq solver (MIT), released here as CC0; baseline from the public
> squares-in-squares community. Official metric v17 by Kaggle.

If an upstream author asks for a layout to be removed, replace that puzzle from
`manifests/selections.json` and re-run `make verify`.
