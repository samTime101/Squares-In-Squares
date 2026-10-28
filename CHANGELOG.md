# Changelog

All totals below are the **official competition metric v17**, run on the exact
decimal text that would be submitted. Lower is better. A candidate only counts
if it has **0 rejected puzzles**.

## v1.12.0 — 2026-10-28 — 22.26413286984186

**Gain: 0.001214605758** over v1.11.0, **0.027267884695** over the v4 baseline.
221 whole puzzles differ from v4. 500,500 rows; 0 rejected.

| | value |
|---|---:|
| Previous total (v1.11.0) | 22.26534747560024 |
| New total | 22.26413286984186 |
| Gain this jump | 0.001214605758 |
| Gain vs v4 baseline | 0.027267884695 |
| Puzzles different from v4 | 221 / 1000 |
| Rows | 500,500 |
| Rejected | 0 |
| sha256 | `c528417c1afba43cb184c0bfc37ffe6e9df58eb9ffed361c983f774650389d92` |

Trigger: a fresh scan of every refreshed public portfolio downloaded from
Kaggle found **busyaprime’s v3**
[`33 | Squares in Squares FQ-Quenched Packings`](https://www.kaggle.com/datasets/busyaprime/squares-in-squares-fq-quenched-packings)
(CC BY 4.0, 2026-10-28 10:14 UTC, 28 puzzles). Twenty of its whole puzzles beat
the v1.11 official `L`: 14 upgrade alexchilton v18 layouts, one upgrades the
v1.11 fault-line DP layout at `n = 917`, and five are new replacements
(`n = 421, 645, 760, 925, 992`). The largest incremental contributions:

| n | ΔL vs v1.11 | contribution `ΔL/sqrt(n)` |
|---:|---:|---:|
| 546 | 0.005542237 | 0.000237186 |
| 808 | 0.006671634 | 0.000234707 |
| 992 | 0.004421588 | 0.000140386 |
| 857 | 0.003007465 | 0.000102733 |
| 760 | 0.002296315 | 0.000083296 |
| 933 | 0.002336817 | 0.000076504 |
| 421 | 0.001478048 | 0.000072036 |
| 699 | 0.001462987 | 0.000055335 |
| 925 | 0.001669369 | 0.000054889 |
| 866 | 0.001180308 | 0.000040108 |

The remaining ten add `0.000116811`. All twenty layouts are stored whole in
`data/busyaprime_v3.csv` (16,156 rows, sha256 `9fde168a…`), decimal text
verbatim, no row splicing. Credit: busyaprime (dataset, CC BY 4.0), Evan
Daniel’s `fq` (MIT), and the public starting packings credited in the dataset
description, including Malyshev Danil, ntumlnoob, Nilanjan Saha, alexchilton
and kirilltym. Output redistribution follows CC BY 4.0.

Validation: the 20-puzzle candidate scored **0 rejected** at
`22.26413286984186`; the full 1,000-puzzle file scored **0 rejected** at the
same total; `make reproduce`, `make verify` and `make from-sources` all match
byte-for-byte.

## v1.11.0 — 2026-10-28 — 22.26534747560024

**Gain: 0.000053028400** over v1.10.0, **0.026053278937** over the v4 baseline.
216 whole puzzles differ from v4. 500,500 rows; 0 rejected.

| | value |
|---|---:|
| Previous total (v1.10.0) | 22.265400504000624 |
| New total | 22.26534747560024 |
| Gain this jump | 0.000053028400 |
| Gain vs v4 baseline | 0.026053278937 |
| Puzzles different from v4 | 216 / 1000 |
| Rows | 500,500 |
| Rejected | 0 |
| sha256 | `27847666ee8515ff9bb0d84dd181fc140c61bbe18b24e9bd0d4c02c2085481f9` |

Trigger: extending alexchilton’s CC0 **fault-line dynamic program**
(`fault_dp.py`, in the same `squares-in-squares-starter-kit` project as the v18
layouts) across **every band** for `50 ≤ n ≤ 1000`, seeded with the cached
gadget portfolio, produced two whole-puzzle wins over the v1.10 layouts:

| n | ΔL vs v1.10 | contribution `ΔL/sqrt(n)` | cumulative vs v4 |
|---:|---:|---:|---:|
| 856 | 0.000005820810 | 0.000000198951 | 0.000272858236 |
| 917 | 0.001599781796 | 0.000052829449 | 0.000509070109 |

Both were already alexchilton v18 layouts; the fault-line DP improves them
in place. The layouts are stored whole in `data/fault_dp_v21.csv` (1,773 rows,
sha256 `0586a327…`), plain decimal text, with no row splicing. Credit:
alexchilton’s CC0 fault-line DP; output released here as CC0.

Validation: the two-puzzle subset scored **0 rejected**; the full 1,000-puzzle
file scored **0 rejected** at exactly `22.26534747560024`; `make reproduce`,
`make verify` and `make from-sources` all match byte-for-byte.

## v1.10.0 — 2026-10-28 — 22.265400504000624

**Gain: 0.000339426708** over v1.9.0, **0.026000250537** over the v4 baseline.
216 whole puzzles differ from v4. 500,500 rows; 0 rejected.

| | value |
|---|---:|
| Previous total (v1.9.0) | 22.265739930709113 |
| New total | 22.265400504000624 |
| Gain this jump | 0.000339426708 |
| Gain vs v4 baseline | 0.026000250537 |
| Puzzles different from v4 | 216 / 1000 |
| Rows | 500,500 |
| Rejected | 0 |
| sha256 | `cbec3b7ea3112eb58833fc7701a275a034cf13953f085bbcfdd865e52a61167a` |

Trigger: an `fq quench` sweep (kick and shrink modes, `--loosen 1.02`,
`--hops 8`, `--hop-sigma 0.01`, seed 1) over the 183 alexchilton v18 layouts.
Seven whole puzzles improved; `n = 370` is the largest at `0.000192` of the
metric, and `n = 744` enters the all-time top ten:

| n | ΔL | contribution `ΔL/sqrt(n)` |
|---:|---:|---:|
| 370 | 0.003697972635 | 0.000192248443 |
| 456 | 0.001881149030 | 0.000088092875 |
| 744 | 0.001599785804 | 0.000058650993 |
| 704 | 0.000007460716 | 0.000281186 |
| 547 | 0.000001783100 | 0.000076240 |
| 602 | 0.000001676441 | 0.000068327 |
| 643 | 0.000000219214 | 0.000008645 |

The layouts are stored whole in `data/fq_v20_refinement.csv` (4,066 rows,
sha256 `ad79a038…`), `repr(float)` text, no row splicing. `n = 704` came from
the kick run, the other six from shrink. Credit: evand’s MIT-licensed
[`square-packing`](https://github.com/evand/square-packing) `fq` solver; output
released here as CC0.

Validation: the seven-puzzle subset scored **0 rejected**; the full 1,000-puzzle
file scored **0 rejected** at exactly `22.265400504000624`; `make reproduce`,
`make verify` and `make from-sources` all match byte-for-byte.

## v1.9.0 — 2026-10-28 — 22.265739930709113

**Gain: 0.000180006207** over v1.8.0, **0.025660823828** over the v4 baseline.
216 whole puzzles differ from v4. 500,500 rows; 0 rejected.

| | value |
|---|---:|
| Previous total (v1.8.0) | 22.265919936916490 |
| New total | 22.265739930709113 |
| Gain this jump | 0.000180006207 |
| Gain vs v4 baseline | 0.025660823828 |
| Puzzles different from v4 | 216 / 1000 |
| Rows | 500,500 |
| Rejected | 0 |
| sha256 | `a4dbbf3f3a5d42e48c27642082c56ca5e235e0e6a8d97a61f245512b7fa05b70` |

Trigger: `franciscouzo/square-packing` commit `3a4d95c` (2026-10-27 19:42,
“Land the browser record at 130”) published a new **`n = 130`** packing at
`L = 11.902430645986529`, with a verified exact rational side
`466915711841738962256077475351530705109199164124122993/39228601764570445403995003040207131754000000000000000`
in `certificates/n130.json`. Our v1.8 `L` was `11.904483032526690`, so the
whole-puzzle gain is `0.002052386540` (`L`), or `0.000180006207` in the metric.
The layout is copied verbatim into `data/couzo_n130.csv`; credit goes to
Francisco Couzo (square-packing live search), refining the packing of PingYou
Ltd (BuddenPing), with earlier construction credit to Nate Chaoweeraprasit
(itsnaka).

A full rescan of every refreshed public repository — bestbryant’s 2026-10-28
maintenance cycle (their own score is 22.26831277437718, above ours), couzo,
TheSnakeFang, nayan268, rushikesh648, Ujjwalupreti and amin076 — found **no other
win above `1e-7`**. The `fq` sweep over the v18 layouts that was running in
parallel is not included in this release.

Validation: the `n = 130` subset scored **0 rejected**; the full 1,000-puzzle
file scored **0 rejected** at exactly `22.265739930709113`; the text-preserving
merge reproduced the same sha256.

## v1.8.0 — 2026-10-28 — 22.265919936916490

**Gain: 0.014557619964** over v1.7.0, **0.025480817621** over the v4 baseline.
215 whole puzzles differ from v4; v1.8 replaces or upgrades 183 of them with the
refreshed **alexchilton v18** portfolio. 500,500 rows; 0 rejected.

| | value |
|---|---:|
| Previous total (v1.7.0) | 22.280477556880594 |
| New total | 22.265919936916490 |
| Gain this jump | 0.014557619964 |
| Gain vs v4 baseline | 0.025480817621 |
| Puzzles different from v4 | 215 / 1000 |
| Rows | 500,500 |
| Rejected | 0 |
| sha256 | `faa01f1374d1a1aaa8eb5f80d523222fced13ee660e50bfdc8fa0843a3713cd3` |

Trigger: `alexchilton/squares-in-squares-starter-kit` published **v18** at
03:18 UTC on 2026-10-28, with a newer `best_current.csv` (25,742,315 bytes,
sha256 `c26e41f49a62cc2010022262ae9505c6f8e8180765ab015b6cfe847d6a4bf5ba`). The
previous portfolio scan had used v16; rescanning every whole puzzle in v18
against the **v1.7 official per-puzzle `L`** found **183 wins** above the `1e-7`
screen: **139 new puzzles and 44 upgrades** of existing replacements. Each is
copied whole and verbatim into `data/alex18_refresh.csv` (donor
`alex18_refresh`), never row-spliced.

Thirteen of the 196 v18 layouts that would have won against v1.5 are now
superseded by the v1.5–v1.7 `fq` work and were not used. The other new public
portfolio, `busyaprime/squares-in-squares-fq-quenched-packings` v1, has 31 wins
against v1.5 but **adds no new puzzle**: every one is already covered by v18, and
at `n = 808` its layout differs from v18 by only `3.55e-15`, so the v18 text was
kept.

Largest single-puzzle `L` improvements over v1.7: `917` (0.013816), `744`
(0.010682), `815` (0.010470), `549` (0.010267) and `978` (0.009484); their
metric contributions are `0.001956`, 13.4% of the jump. The full 215-row
breakdown is in `manifests/selections.json`.

Validation: the 183 replaced puzzles scored **0 rejected** as a subset; the full
1,000-puzzle file scored **0 rejected** at exactly
`22.265919936916490`; the text-preserving merge reproduced the same sha256.

## v1.7.0 — 2026-10-27 — 22.280477556880594

**Gain: 0.000268053746** over v1.6.0, **0.010923197657** over the v4 baseline.
76 whole puzzles differ from v4; v1.7 upgrades 37 of them with a full `fq` sweep.
500,500 rows; 0 rejected.

| | value |
|---|---:|
| Previous total (v1.6.0) | 22.28074561062654 |
| New total | 22.280477556880594 |
| Gain this jump | 0.000268053746 |
| Gain vs v4 baseline | 0.010923197657 |
| Puzzles different from v4 | 76 / 1000 |
| Rows | 500,500 |
| Rejected | 0 |
| sha256 | `7ab279653e6494643f129e9064b54c2426338bdc2b2cdc0575efc16784a3e7f8` |

Trigger: the public-source searches were exhausted — the scans of the lightningv08
layout atlas, lucifer19's *think-pack-ship* inputs, the newer portfolios and thousands
of exact-rational certificates all returned **0 wins** — so v1.6's own unfinished step
was finally run properly. evand's `fq` refiner was applied to **every one of the 76
replacement layouts**, in both modes (kick `--loosen 1.01 --kick 0.004`; shrink/hop
`--loosen 1.02 --shrink --hops 8 --hop-sigma 0.01`) with seeds 1 and 2: 304 `quench`
runs. **40 of the 76 had never been locally refined** — the earlier batches covered only
36 — and those 40 supplied almost all of the gain. 37 puzzles beat their current `L` by
more than the `1e-7` screen; each is stored whole, as binary64 `repr(float)` text, in
`data/fq_v17_refinement.csv` (donor `fq_v17_refinement`).

The five biggest wins are `934` (0.001951) + `649` (0.001369) + `755` (0.001249) + `816` (0.001118) + `919` (0.000550) in `L`; together they are 82.2% of this jump.
18 of the 37 are `L` gains above `1e-5`. This is what the earlier passes were
leaving on the table: v1.3, v1.5 and v1.6 only ever re-refined layouts that had *already*
been through `fq`, so they were measuring second-order squeezes of a handful of puzzles,
while most of the 76 had never been offered to the refiner at all.

<details open>
<summary>The 37 replacements, ranked by ΔL in this jump</summary>

| n | ΔL vs v1.6 | contribution | mode | seed |
|---:|---:|---:|---|---:|
| 934 | 0.001951010 | 0.000063839 | kick | 2 |
| 649 | 0.001368677 | 0.000053725 | kick | 2 |
| 755 | 0.001249168 | 0.000045462 | shrink | 2 |
| 816 | 0.001118188 | 0.000039144 | kick | 2 |
| 919 | 0.000549961 | 0.000018142 | shrink | 2 |
| 923 | 0.000524061 | 0.000017250 | kick | 2 |
| 924 | 0.000198197 | 0.000006520 | kick | 1 |
| 601 | 0.000151740 | 0.000006190 | shrink | 1 |
| 690 | 0.000132710 | 0.000005052 | shrink | 1 |
| 546 | 0.000056703 | 0.000002427 | shrink | 1 |
| 739 | 0.000042337 | 0.000001557 | shrink | 2 |
| 794 | 0.000042337 | 0.000001502 | shrink | 2 |
| 976 | 0.000041035 | 0.000001313 | shrink | 1 |
| 465 | 0.000037922 | 0.000001759 | kick | 2 |
| 600 | 0.000037716 | 0.000001540 | kick | 2 |
| 682 | 0.000017991 | 0.000000689 | shrink | 1 |
| 997 | 0.000017729 | 0.000000561 | kick | 1 |
| 694 | 0.000011508 | 0.000000437 | shrink | 1 |
| 646 | 0.000007695 | 0.000000303 | kick | 2 |
| 860 | 0.000006048 | 0.000000206 | kick | 1 |
| 991 | 0.000005001 | 0.000000159 | kick | 2 |
| 915 | 0.000001955 | 0.000000065 | shrink | 2 |
| 977 | 0.000000889 | 0.000000028 | shrink | 1 |
| 980 | 0.000000884 | 0.000000028 | shrink | 1 |
| 704 | 0.000000825 | 0.000000031 | kick | 2 |
| 598 | 0.000000549 | 0.000000022 | shrink | 2 |
| 750 | 0.000000379 | 0.000000014 | shrink | 1 |
| 683 | 0.000000360 | 0.000000014 | shrink | 1 |
| 582 | 0.000000251 | 0.000000010 | shrink | 1 |
| 446 | 0.000000251 | 0.000000012 | shrink | 1 |
| 791 | 0.000000251 | 0.000000009 | shrink | 2 |
| 405 | 0.000000251 | 0.000000012 | shrink | 1 |
| 848 | 0.000000248 | 0.000000009 | shrink | 1 |
| 737 | 0.000000194 | 0.000000007 | shrink | 2 |
| 736 | 0.000000144 | 0.000000005 | shrink | 1 |
| 928 | 0.000000130 | 0.000000004 | shrink | 2 |
| 501 | 0.000000116 | 0.000000005 | shrink | 1 |

</details>

The sweep supersedes the previous donor of all 37 puzzles: 16 came from
`best_current.csv` (alexchilton v16), 8 from the v1.5 `fq` file, 6 from `kmmmvs` v56,
6 from the v1.3 `fq` file and 1 (`n = 923`) from chaydavs. Because `n = 923` was
chaydavs's only selected layout, that donor is no longer referenced; its entry was
removed from `manifests/sources.json` and it remains credited in `THIRD_PARTY.md`. The
donor count is unchanged at 17, all of them used by the result.

Validation: structure OK; official total `22.280477556880594`; 0 rejected;
per-puzzle `L` matches `manifests/official_L.json`; byte-identical rebuild from
committed data; byte-identical re-extraction from all 17 donors.

Commit: `feat(refine): full fq sweep over all 76 replaced layouts; official 22.2804775569, 0 rejected`.

## v1.6.0 — 2026-10-27 — 22.280745610626540

**Gain: 0.000014366764** over v1.5.0, **0.010655143911** over the v4 baseline.
76 whole puzzles differ from v4; v1.6 upgrades 3 of them with a second `fq` sweep.
500,500 rows; 0 rejected.

| | value |
|---|---:|
| Previous total (v1.5.0) | 22.280759977390154 |
| New total | 22.280745610626540 |
| Gain this jump | 0.000014366764 |
| Gain vs v4 baseline | 0.010655143911 |
| Puzzles different from v4 | 76 / 1000 |
| Rows | 500,500 |
| Rejected | 0 |
| sha256 | `c344d727b076c35dbd47262cb5e1540ee2501a9af236ff066609634ab2a8ca3c` |

Trigger: evand’s `fq` refiner was run again, this time over **all 76 v1.5
replacement layouts** rather than the 14 v1.4 layouts of the previous pass. Each
layout was offered to two modes — a small kick (`--loosen 1.01 --kick 0.004
--seed 1`) and a shrink/hop continuation (`--loosen 1.02 --shrink --hops 8
--hop-sigma 0.01 --seed 1`) — and the better result was kept only when it beat
the current `L` by more than `1e-7`. Three puzzles cleared that screen; the
other 73 either regressed, moved by less than the screen, or reproduced their
current layout. Each accepted layout is stored whole, as binary64
`repr(float)` text, in `data/fq_v16_refinement.csv` (donor
`fq_v16_refinement`).

| n | ΔL vs v1.5 | contribution | mode |
|---:|---:|---:|---|
| 797 | 0.000323858 | 0.000011472 | kick |
| 644 | 0.000056702 | 0.000002234 | shrink |
| 260 | 0.000010654 | 0.000000661 | shrink |

For `n = 797` the kick mode (`28.745423978561632 → 28.745100120100535`) beat the
shrink continuation (`→ 28.745107917171900`); for `n = 644` and `n = 260` the
shrink mode won. All three improvements are two to three orders of magnitude
below the `0.000162465` of v1.5, because the layouts being refined were already
the output of an `fq` pass — this is a second-order squeeze, not a new
construction.

Validation: structure OK; official total `22.280745610626540`; 0 rejected;
per-puzzle `L` matches `manifests/official_L.json`; byte-identical rebuild from
committed data; byte-identical re-extraction from all 17 donors.

Commit: `feat(refine): second fq sweep over the 76 replaced layouts; official 22.2807456106, 0 rejected`.

## v1.5.0 — 2026-10-27 — 22.280759977390154

**Gain: 0.000162464550** over v1.4.0, **0.010640777147** over the v4 baseline.
76 whole puzzles differ from v4; v1.5 upgrades 12 of them with `fq` refinement.
500,500 rows; 0 rejected.

| | value |
|---|---:|
| Previous total (v1.4.0) | 22.280922441940465 |
| New total | 22.280759977390154 |
| Gain this jump | 0.000162464550 |
| Gain vs v4 baseline | 0.010640777147 |
| Puzzles different from v4 | 76 / 1000 |
| Rows | 500,500 |
| Rejected | 0 |
| sha256 | `cd2853e202dba7832b4bfc490641d84cc80108b239e07025154f7aae7fa08a81` |

Trigger: evand’s `fq` smooth-quench refiner (Rust, MIT) was run on all 14 v1.4
layouts in two modes — a small kick (`--loosen 1.01 --kick 0.004 --seed 1`) and
a shrink/hop continuation (`--loosen 1.02 --shrink --hops 8 --hop-sigma 0.01
--seed 1`). The better mode per puzzle improved 12 layouts by `3.7e-6` to
`1.1e-3` in `L`. `n = 411` and `n = 590` moved by only `5.0e-9` and `4.0e-9`
and were discarded. Each accepted layout is stored whole, as binary64
`repr(float)` text, in `data/fq_v15_refinement.csv` (donor
`fq_v15_refinement`).

| n | ΔL vs v1.4 | contribution | mode |
|---:|---:|---:|---|
| 737 | 0.001061407 | 0.000039097 | shrink |
| 704 | 0.000850870 | 0.000032068 | shrink |
| 792 | 0.000827660 | 0.000029410 | shrink |
| 683 | 0.000617491 | 0.000023628 | shrink |
| 736 | 0.000511041 | 0.000018837 | shrink |
| 416 | 0.000232492 | 0.000011399 | shrink |
| 638 | 0.000080044 | 0.000003169 | shrink |
| 703 | 0.000058900 | 0.000002221 | kick |
| 598 | 0.000051691 | 0.000002114 | kick |
| 928 | 0.000007351 | 0.000000241 | shrink |
| 977 | 0.000004936 | 0.000000158 | shrink |
| 915 | 0.000003690 | 0.000000122 | shrink |

Validation: structure OK; official total `22.280759977390154`; 0 rejected;
per-puzzle `L` matches `manifests/official_L.json`; byte-identical rebuild from
committed data; byte-identical re-extraction from all 16 donors.

Commit: `feat(refine): fq kick/shrink on v1.4 layouts; official 22.2807599774, 0 rejected`.

## v1.4.0 — 2026-10-27 — 22.280922441940465

**Gain: 0.002070028828** over v1.3.0, **0.010478312597** over the v4 baseline.
76 whole puzzles differ from v4: 6 new replacements and 8 upgrades of puzzles
that were already replaced. 500,500 rows; 0 rejected.

| | value |
|---|---:|
| Previous total (v1.3.0) | 22.282992470768228 |
| New total | 22.280922441940465 |
| Gain this jump | 0.002070028828 |
| Gain vs v4 baseline | 0.010478312597 |
| Puzzles different from v4 | 76 / 1000 |
| Rows | 500,500 |
| Rejected | 0 |
| sha256 | `73c656200c61806b875d7e16d4502052418e871a43281d0466f1a6fc5820b6f0` |

Trigger: a scan of the newer public portfolios
[`kmmmvs` v59](https://www.kaggle.com/datasets/kmmmvs/squares-in-squares-best-packings)
and
[`alexchilton` v17](https://www.kaggle.com/datasets/alexchilton/squares-in-squares-starter-kit),
plus about 5,600 exact-rational certificates from Mishapolk, Couzo and Joost de
Winter. Fourteen CSV layouts beat the v1.3 layouts by `1.0e-7` to `1.2e-2` in
`L`; they are copied verbatim into `data/v14_public_refresh.csv` (donor
`v14_public_refresh`). The certificate layouts use the half-angle column
`t = tan(theta/2)`; after correct conversion they added no improvement above
the `1e-7` screen. Three earlier apparent certificate wins were an artifact of
treating `t` as radians and were rejected by the official metric before being
dropped.

<details open>
<summary>The 14 replacements, ranked by contribution</summary>

| n | ΔL vs v1.3 | contribution | note |
|---:|---:|---:|---|
| 683 | 0.011530264 | 0.000441193 | upgraded layout |
| 736 | 0.011376930 | 0.000419359 | upgraded layout |
| 737 | 0.011086638 | 0.000408382 | upgraded layout |
| 792 | 0.011210968 | 0.000398364 | upgraded layout |
| 411 | 0.005090342 | 0.000251088 | new replacement |
| 590 | 0.003395127 | 0.000139775 | new replacement |
| 598 | 0.000191643 | 0.000007837 | upgraded layout |
| 703 | 0.000060828 | 0.000002294 | new replacement |
| 915 | 0.000025318 | 0.000000837 | upgraded layout |
| 977 | 0.000025318 | 0.000000810 | upgraded layout |
| 638 | 0.000001061 | 0.000000042 | upgraded layout |
| 416 | 0.000000777 | 0.000000038 | new replacement |
| 928 | 0.000000156 | 0.000000005 | new replacement |
| 704 | 0.000000104 | 0.000000004 | new replacement |

</details>

Source mix of the 76 replacements: 33 from `best_current.csv` (dataset v16),
9 from `kmmmvs` v56, 1 from `chaydavs` (MIT), 10 from Amund Kristiansen’s CC0
packings, 9 refined here with `fq`, and 14 from the v1.4 refresh (9 from
`kmmmvs` v59 `submission.csv`, 5 from alexchilton v17 `best_current.csv`).

Validation: structure OK; official total `22.280922441940465`; 0 rejected;
per-puzzle `L` matches `manifests/official_L.json`; byte-identical rebuild from
committed data; byte-identical re-extraction from all 15 donors.

Commit: `feat(merge): public v59/v17 refresh; official 22.2809224419, 0 rejected`.

## v1.3.0 — 2026-10-27 — 22.282992470768228

**Gain: 0.000073391579** over v1.2.0, **0.008408283769** over the v4 baseline.
70 whole puzzles differ from v4: 8 new replacements and 1 upgrade of a puzzle
that was already replaced. 500,500 rows; 0 rejected.

| | value |
|---|---:|
| Previous total (v1.2.0) | 22.283065862347105 |
| New total | 22.282992470768228 |
| Gain this jump | 0.000073391579 |
| Gain vs v4 baseline | 0.008408283769 |
| Puzzles different from v4 | 70 / 1000 |
| Rows | 500,500 |
| Rejected | 0 |
| sha256 | `82f7e7aefec2135dbcd4fe53a3e20cf5b2323fd3a0629e1abee84ab699d8c149` |

Trigger: local refinement with evand’s
[`square-packing`](https://github.com/evand/square-packing) `fq` smooth-quench
solver (Rust, MIT). Two modes were run from the v1.2 layouts: a small kick
(`--loosen 1.01 --kick 0.004`) and a shrink/hop continuation
(`--loosen 1.02 --shrink --hops 8 --hop-sigma 0.01`). Nine layouts improved by
`6.9e-7` to `1.3e-3` in `L`. Each refined layout is stored whole in
`data/fq_v13_refinement.csv` (donor `fq_v13_refinement`, CC0); coordinates are
the solver’s binary64 output written as `repr(float)`, and the official metric
certifies them with 0 rejections.

<details open>
<summary>The 9 replacements, ranked by contribution</summary>

| n | ΔL vs v1.2 | contribution | note |
|---:|---:|---:|---|
| 860 | 0.001302941191 | 0.000044429926 | new replacement |
| 555 | 0.000440191280 | 0.000018685079 | new replacement |
| 997 | 0.000246341736 | 0.000007801721 | new replacement |
| 996 | 0.000055189234 | 0.000001748738 | upgraded layout |
| 991 | 0.000009566208 | 0.000000303881 | new replacement |
| 600 | 0.000003748401 | 0.000000153028 | new replacement |
| 750 | 0.000003653234 | 0.000000133397 | new replacement |
| 990 | 0.000003577782 | 0.000000113709 | new replacement |
| 980 | 0.000000691835 | 0.000000022100 | new replacement |

</details>

Source mix of the 70 replacements: 39 from `best_current.csv` (dataset v16),
11 from `kmmmvs` v56, 1 from `chaydavs` (MIT), 10 from Amund Kristiansen’s
CC0 packings, and 9 refined here with `fq`.

Validation: structure OK; official total `22.282992470768228`; 0 rejected;
per-puzzle `L` matches `manifests/official_L.json`; byte-identical rebuild from
committed data; byte-identical re-extraction from all 14 donors.

Commit: `feat(refine): fq shrink/hop refinements; official 22.2829924708, 0 rejected`.

## v1.2.0 — 2026-10-27 — 22.283065862347105

**Gain: 0.000803703293** over v1.1.0, **0.008334892190** over the v4 baseline.
62 whole puzzles differ from v4: 8 new replacements and 2 upgrades of puzzles
that were already replaced. 500,500 rows; 0 rejected.

| | value |
|---|---:|
| Previous total (v1.1.0) | 22.283869565640465 |
| New total | 22.283065862347105 |
| Gain this jump | 0.000803703293 |
| Gain vs v4 baseline | 0.008334892190 |
| Puzzles different from v4 | 62 / 1000 |
| Rows | 500,500 |
| Rejected | 0 |
| sha256 | `1c84c3e0c81ac65881dd4b8cc22c31c9905969046dbbddc718770787418ff03a` |

Trigger: a scan of all 1,897 public `.cert` files collected in
[`jlevy/squares`](https://github.com/jlevy/squares), which surfaced Amund
Kristiansen’s CC0 certificate packets for issues
[#798](https://github.com/jlevy/squares/issues/798) and
[#819](https://github.com/jlevy/squares/issues/819). Ten input packings beat the
v1.1 layouts under the official metric, by `5.4e-5` to `6.2e-3` in `L`. The
input files are binary64 centres already dilated by `1e-12`, with angles in
degrees; the merge copies the centre text verbatim and writes
`repr(math.radians(angle_deg))` for the metric’s radian convention.

<details open>
<summary>The 10 replacements, ranked by contribution</summary>

| n | ΔL vs v1.1 | contribution | note |
|---:|---:|---:|---|
| 334 | 0.006170950 | 0.000337659 | new replacement |
| 376 | 0.003613175 | 0.000186335 | upgraded layout |
| 377 | 0.002980700 | 0.000153514 | new replacement |
| 343 | 0.000880148 | 0.000047524 | new replacement |
| 504 | 0.000765194 | 0.000034084 | upgraded layout |
| 379 | 0.000310564 | 0.000015953 | new replacement |
| 502 | 0.000257012 | 0.000011471 | new replacement |
| 344 | 0.000160265 | 0.000008641 | new replacement |
| 458 | 0.000123370 | 0.000005765 | new replacement |
| 382 | 0.000053897 | 0.000002758 | new replacement |

</details>

Source mix of the 62 replacements: 40 from `best_current.csv` (dataset v16),
11 from `kmmmvs` v56, 1 from `chaydavs` (MIT), and 10 from Amund Kristiansen’s
CC0 packings.

Validation: structure OK; official total `22.283065862347105`; 0 rejected;
per-puzzle `L` matches `manifests/official_L.json`; byte-identical rebuild from
committed data; byte-identical re-extraction from all 13 public donors.

Commit: `feat(merge): 10 amundsk layouts; official 22.2830658623, 0 rejected`.

## v1.1.0 — 2026-10-27 — 22.283869565640465 (superseded by v1.2.0)

**Gain: 0.000146398555** over v1.0.0, **0.007531188897** over the v4 baseline.
54 whole puzzles differ from v4 (`n = 501` is new, 10 existing replacements were
upgraded); 946 unchanged. 500,500 rows; 0 rejected.

| | value |
|---|---:|
| Previous total (v1.0.0) | 22.284015964195525 |
| New total | 22.283869565640465 |
| Gain this jump | 0.000146398555 |
| Gain vs v4 baseline | 0.007531188897 |
| Puzzles different from v4 | 54 / 1000 |
| Rows | 500,500 |
| Rejected | 0 |
| sha256 | `e864cf4ad4858fefe9305341497b9c704cb1e6dba3cefe4ce9623bd73aeb82da` |

Trigger: `kmmmvs/squares-in-squares-best-packings` was refreshed to **v56**
(2026-10-27 05:57, sha256
`6663fbbd3b6fc0514ac2f495476a2dcb726d02fc83471b42e9ee875718b1da71`). Eleven
puzzles beat the v1.0 layouts by more than `1e-6` under the official metric;
ten of them were already replaced in v1.0, so only their layouts changed, while
`n = 501` was newly added. All eleven come from the refreshed `kmmmvs` v56
portfolio.

<details open>
<summary>The 11 upgraded/added puzzles, ranked by contribution</summary>

| n | ΔL vs v4 | contribution | note |
|---:|---:|---:|---|
| 405 | 0.003634820 | 0.000180616 | upgraded layout |
| 446 | 0.003635820 | 0.000172161 | upgraded layout |
| 582 | 0.003638820 | 0.000150834 | upgraded layout |
| 791 | 0.003602036 | 0.000128074 | upgraded layout |
| 501 | 0.002783622 | 0.000124363 | **new** replacement |
| 848 | 0.003602036 | 0.000123694 | upgraded layout |
| 849 | 0.003602036 | 0.000123622 | upgraded layout |
| 908 | 0.003602036 | 0.000119538 | upgraded layout |
| 969 | 0.003602036 | 0.000115714 | upgraded layout |
| 792 | 0.002337339 | 0.000083054 | upgraded layout |
| 736 | 0.001666562 | 0.000061430 | upgraded layout |

</details>

Validation: structure OK; official total `22.283869565640465`; 0 rejected;
per-puzzle `L` matches `manifests/official_L.json`; byte-identical rebuild from
committed data; byte-identical re-extraction from all three public donors.

Commit: `feat(merge): upgrade 11 puzzles from kmmmvs v56; official 22.2838695656`.

## v1.0.0 — 2026-10-27 — 22.284015964195525 (superseded by v1.1.0)

**Gain: 0.007384790342** over the v4 baseline. 53 whole puzzles replaced;
947 unchanged. 500,500 rows; 0 rejected.

| | value |
|---|---:|
| Previous total | 22.291400754537293 |
| New total | 22.284015964195525 |
| Gain | 0.007384790342 |
| Puzzles replaced | 53 / 1000 |
| Rows | 500,500 |
| Rejected | 0 |
| sha256 | `5e3927e27c55a945b575e5512b90fca57e9b5e1115077d0f37734492b5cb158a` |

Selection rule: replace a puzzle only when the official-metric `L` improves by
more than `1e-6`, and never replace a puzzle the metric rejected.

Sources of the 53 replacements:

- `alexchilton/squares-in-squares-starter-kit`, `best_current.csv`, dataset v16,
  sha256 `a8812653f80c15b641659b19181e12b425f064fbce23d8b0c4d236b512e56789`
  — 52 puzzles, decimal text copied verbatim;
- `chaydavs/squares-in-squares`, `data/portfolio_v2lp.npz` at commit
  `ddb32bed3f3f1d34c2ab0067684504a4677bc509`, sha256
  `d50f301434f4a757ad01ebcaee0c3c219408acd6c3fa124873ae7eb50bd0f383`
  — puzzle `n = 923`, float64 layout dilated about the origin by `1e-12`.

Top contributors (cumulative top 10 = `0.005279381`, 71.5% of the gain):

<details open>
<summary>All 53 replacements, ranked by contribution</summary>

| n | ΔL | contribution | source |
|---:|---:|---:|---|
| 335 | 0.019180216 | 0.001047927 | best_current.csv |
| 373 | 0.019366643 | 0.001002767 | best_current.csv |
| 412 | 0.019180216 | 0.000944941 | best_current.csv |
| 454 | 0.019407216 | 0.000910826 | best_current.csv |
| 915 | 0.007923246 | 0.000261934 | best_current.csv |
| 977 | 0.007923246 | 0.000253487 | best_current.csv |
| 453 | 0.004967795 | 0.000233407 | best_current.csv |
| 260 | 0.003604779 | 0.000223559 | best_current.csv |
| 797 | 0.006223084 | 0.000220433 | best_current.csv |
| 405 | 0.003624417 | 0.000180099 | best_current.csv |
| 446 | 0.003625417 | 0.000171668 | best_current.csv |
| 696 | 0.004336012 | 0.000164356 | best_current.csv |
| 644 | 0.004006454 | 0.000157876 | best_current.csv |
| 582 | 0.003628417 | 0.000150403 | best_current.csv |
| 689 | 0.003495525 | 0.000133169 | best_current.csv |
| 791 | 0.003591634 | 0.000127704 | best_current.csv |
| 848 | 0.003591634 | 0.000123337 | best_current.csv |
| 849 | 0.003591634 | 0.000123265 | best_current.csv |
| 908 | 0.003591634 | 0.000119193 | best_current.csv |
| 969 | 0.003591634 | 0.000115380 | best_current.csv |
| 546 | 0.002357841 | 0.000100906 | best_current.csv |
| 683 | 0.002244380 | 0.000085879 | best_current.csv |
| 737 | 0.002245380 | 0.000082710 | best_current.csv |
| 798 | 0.002143738 | 0.000075888 | best_current.csv |
| 792 | 0.002077215 | 0.000073811 | best_current.csv |
| 736 | 0.001406439 | 0.000051842 | best_current.csv |
| 742 | 0.001132050 | 0.000041559 | best_current.csv |
| 376 | 0.000523427 | 0.000026994 | best_current.csv |
| 547 | 0.000612677 | 0.000026196 | best_current.csv |
| 232 | 0.000396448 | 0.000026028 | best_current.csv |
| 697 | 0.000612677 | 0.000023207 | best_current.csv |
| 751 | 0.000612677 | 0.000022357 | best_current.csv |
| 638 | 0.000517882 | 0.000020503 | best_current.csv |
| 694 | 0.000455602 | 0.000017294 | best_current.csv |
| 465 | 0.000225158 | 0.000010441 | best_current.csv |
| 504 | 0.000156544 | 0.000006973 | best_current.csv |
| 755 | 0.000130451 | 0.000004748 | best_current.csv |
| 601 | 0.000081993 | 0.000003345 | best_current.csv |
| 682 | 0.000082817 | 0.000003171 | best_current.csv |
| 934 | 0.000081039 | 0.000002652 | best_current.csv |
| 690 | 0.000054107 | 0.000002060 | best_current.csv |
| 996 | 0.000059681 | 0.000001891 | best_current.csv |
| 919 | 0.000055951 | 0.000001846 | best_current.csv |
| 649 | 0.000028311 | 0.000001111 | best_current.csv |
| 372 | 0.000018799 | 0.000000975 | best_current.csv |
| 794 | 0.000027293 | 0.000000969 | best_current.csv |
| 739 | 0.000026310 | 0.000000968 | best_current.csv |
| 923 | 0.000028644 | 0.000000943 | portfolio_v2lp.npz |
| 646 | 0.000015245 | 0.000000600 | best_current.csv |
| 598 | 0.000011901 | 0.000000487 | best_current.csv |
| 816 | 0.000011441 | 0.000000401 | best_current.csv |
| 976 | 0.000008127 | 0.000000260 | best_current.csv |
| 924 | 0.000001450 | 0.000000048 | best_current.csv |

</details>

Validation performed before accepting the file:

- 500,500 rows, 1,000 puzzles, each with exactly `n` rows and `square_id = 0..n-1`;
- all coordinates and angles are plain decimal literals;
- official metric v17: total `22.284015964195525`, **0 rejected**;
- per-puzzle `L` matches `manifests/official_L.json` exactly;
- byte-identical rebuild from committed data (`make reproduce`);
- byte-identical re-extraction from the two public sources (`make from-sources`).

Commit: `feat(merge): replace 53 puzzles; official 22.2840159642, 0 rejected`.

## v0.1.0 — baseline — 22.291400754537293

Public-input merge used as the starting point, leaderboard-confirmed at
`22.2914007545`. It is committed as `data/baseline_v4.csv.gz` (sha256
`d81838f35a4aeefb30fed53e044305f963a096ac678017fb94a7e75bdc427d49`) so the
pipeline is bit-reproducible even if upstream datasets change.

At this point 947 of the final 1,000 puzzles already come from this baseline.
The whole gain in v1.0.0 is the 53 replacements above.

Commit: `chore(data): pin the v4 public baseline (22.2914007545)`.

## Rejected candidates (kept as evidence)

These were built during the search and are recorded so the same dead ends are
not repeated. None of them is a valid score.

### Float64 merge — apparent 22.284015910978, **rejected**

Merging the same 53 layouts but round-tripping every coordinate through
float64 (`float()` then `repr`) produced a file that looked slightly better in
float64 (`22.284015910978`) but failed the official overlap certificate:
`n = 5, 29, 911` were rejected in a 17-puzzle official spot check. In the
all-puzzle variant `n = 648` was also rejected. Rejecting a puzzle costs the
grid-ceiling penalty, so the real score was much worse than the baseline.

**Lesson:** exact-contact packings must keep their source decimal text. Binary
sources have no text and need a deliberate dilation (`1e-12` used here).
See `README.md` → “Why the decimal text is never round-tripped through float64”.

### All-puzzle text merge — 22.287597297405807, **rejected**

Taking the best layout for every puzzle (not only improvements over v4) scored
`22.287597297405807` with `n = 648` rejected. Because a rejected puzzle is
penalised, this was a regression. Dropping the rejected puzzle leaves a merge
that is still worse than the per-puzzle-threshold selection in v1.0.0.

### Other avenues with zero gain

- **Rigid rotation of layouts:** no gain. All v4 layouts already have square
  bounding boxes, so rotating them cannot reduce the larger dimension.
- **Monotone “drop-a-square” envelope** across the pool: no gain. The v4 pool
  is already monotone in `n`.
- **Per-puzzle leaderboard bests:** unusable. The public per-puzzle best table is
  stale and polluted by the overlap/angle exploit: the best-per-puzzle sum
  (`22.156`) is *lower* than the legitimate #2 total (`22.109`), which is
  impossible for real packings.
- **Remaining public pool gains:** after v1.0.0, all remaining candidate wins
  found in the public pool were `≤ 2e-5` in total, below the noise of interest.

## Score history summary

| version | total | Δ | notes |
|---|---:|---:|---|
| v0.1.0 | 22.291400754537293 | — | public baseline, LB-confirmed |
| v1.0.0 | 22.284015964195525 | −0.007384790342 | 53 puzzles, 0 rejected |
| v1.1.0 | 22.283869565640465 | −0.000146398555 | +1 puzzle, 11 upgraded, 0 rejected |
