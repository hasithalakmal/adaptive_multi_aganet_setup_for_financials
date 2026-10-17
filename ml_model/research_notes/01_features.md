# Research Note 01 — Feature Engineering & Training Table

**Phase:** 1 · **Date:** 2026-10-16 · **Artifact:** `data/training_table.csv` (423 rows × 27 cols)

## Objective
Construct a leakage-free training table at per-batch granularity, one row per
(dataset × year × model × pattern), with features computable from a *raw sample file only*.

## Method
- **Granularity:** per-batch (423 rows) rather than per-combo (72) — gives real volume
  variance (453–10,000 rows) and 5–6× more training examples.
- **Profiler** (`scripts/01_build_training_table.py`): reads each dataset-year's processed
  data from the DP `raw_data` tables and computes, over the data columns:
  `volume`, `n_columns`, `pct_empty`, `pct_type_inconsistent`, `pct_ocr_noise`,
  `header_cleanliness`, and a composite `estimated_error_rate`
  = min(1, 0.5·type_inconsistency + 0.3·ocr_noise + 0.2·empty).
- **Decision variables:** `ai_model` ∈ {gptoss-20b, gptoss-120b, qwen}, `pattern` ∈ {pipeline, planner, p2p}.
- **Targets:** `weighted_accuracy` (data-quality calibration) and a cost-aware `utility`
  = 1.0·acc − 0.2·norm(cost) − 0.1·norm(duration).
- **Audit-only (never used as X):** clean/quar, TP/TN/FP/FN, tokens, rules_mapped, actual accuracy.

## Key decisions & rationale
1. **Features from the sample only (no leakage).** `rules_mapped`, `field_mappings`,
   clean/quarantine counts and accuracy are *outcomes of running a model* — using them to
   *choose* a model would be circular. They are retained for analysis but excluded from X.
2. **Ground-truth error rate is a label, not a feature.** It is unknown for a new file at
   deployment, so the model must rely on the sample-derived `estimated_error_rate` proxy.
3. **Proxy validation.** `estimated_error_rate` vs ground-truth `expected_error_rate`:
   **Pearson r = 0.705** → the proxy captures most of the real signal, justifying its use
   as the deployable data-quality feature.

## Results
- 423 rows written; feature ranges healthy (see run log).
- Per-model mean weighted accuracy (macro over batches): gptoss 0.60 > gptoss120 0.35 > qwen 0.24.

## Limitations
- Volume span limited to sampled data (≤10K rows); large-volume regime not represented (per user decision, no new generated run).
- `snapshotdb` (image/OCR) has degenerate columns → high `pct_empty`; flagged, may be excluded in modelling.
- Single trial per combo → no per-row noise estimate.
