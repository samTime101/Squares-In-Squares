PYTHON ?= python3

.PHONY: all reproduce verify structure from-sources clean

all: verify

# Byte-identical rebuild from the pinned data committed in this repo (~2 s).
reproduce: submission.csv

submission.csv: data/baseline_v4.csv.gz data/selected_layouts.csv.gz \
                manifests/selections.json scripts/merge_final.py
	$(PYTHON) scripts/merge_final.py --out $@

# Full validation: structure + official metric v17 (~90 s).
verify: submission.csv
	$(PYTHON) scripts/verify_submission.py $< --official

# Fast structural check only.
structure: submission.csv
	$(PYTHON) scripts/verify_submission.py $<

# Re-derive the selected layouts from the public sources, then rebuild.
from-sources:
	$(PYTHON) scripts/fetch_sources.py --dest sources
	$(PYTHON) scripts/extract_from_sources.py --sources sources \
		--out build/selected_layouts.csv
	$(PYTHON) scripts/merge_final.py --selected build/selected_layouts.csv \
		--out build/submission_from_sources.csv

clean:
	rm -rf build submission.csv submission_details.csv
