# Official metric (v17)

`metric.py` is a verbatim copy of the competition's official metric, version 17.

- sha256: `312458227c78f56bd5e2eec3dc5fbb8787989422bbf72ce66c3c290048e89733`
- Published by the competition: <https://www.kaggle.com/code/metric/squares-in-squares>
- Public mirror used for the copy: <https://github.com/tiagocabo/kaggle-squares-in-squares>
  at commit `2b187d4cea4ec217825ebb0fb6adb28ab0c7ad3c`

Do not modify this file.  The reported score depends on the exact interval
arithmetic, decimal parsing and multiprocessing behaviour of this version.
`manifests/sources.json` pins the hash, and every `make verify` run checks the
metric output against the pinned per-puzzle L values.

Note: the metric writes `submission_details.csv` into the current working
directory.  That file is ignored by git.
