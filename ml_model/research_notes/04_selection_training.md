# Research Note 04 — Selection Model: Design & Training Methodology (RQ3)

**Phase:** 3 · **Date:** 2026-10-16 · **Script:** `scripts/02_analysis_and_models.py`
**Artifacts:** `models/selector_best.pkl`, `models/cv_results.csv`

## Objective
Design and train a **model selector** that, given a *new* supplier's sample file (before any AI run),
recommends the best (AI model, communication pattern) combination to maximise data-quality outcome.

## Problem framing

### Why not a direct classifier?
A 9-class classifier (one class per model×pattern combo) requires labelled examples at the
*dataset* level. With 8 base datasets, there are at most 8 labelled examples — far too few for a
9-class problem. A direct classifier would memorise one or two training datasets and generalise
to nothing.

### Predict-then-rank
Instead we train a **regressor** that predicts `weighted_accuracy` given `(file_features, model, pattern)`.
At inference for a new file:
1. Enumerate all 9 (model × pattern) candidates.
2. Predict a score for each.
3. Return the **argmax** as the recommendation.

This approach:
- Reuses all 423 per-batch rows (not just 8 dataset-level aggregates).
- Naturally supports the cost-aware utility extension.
- Enables top-k recommendations and ranked tables (useful for the UI).
- Works even when point-prediction quality (R²) is low, because *relative ranking* is all that matters.

## Features
All features must be computable from a raw sample file **before** any AI run — any feature derived
from the pipeline output would be data-leakage.

| Feature | Type | Rationale |
|---|---|---|
| `file_type` (one-hot: CSV/XML/XLSX/PDF/JPG) | Categorical | Non-tabular formats need more AI effort |
| `volume` (log-transformed) | Numeric | Large files behave differently |
| `n_columns` | Numeric | Schema complexity |
| `pct_empty` | Numeric | Missing-value density |
| `pct_type_inconsistent` | Numeric | Mixed-type columns |
| `pct_ocr_noise` | Numeric | OCR/image artefacts |
| `header_cleanliness` | Numeric | Header normalisation burden |
| `estimated_error_rate` | Numeric (composite) | Proxy for expected data quality |
| `ai_model` (one-hot: gptoss / gptoss120 / qwen) | Categorical | Decision variable |
| `pattern` (one-hot: pipeline / planner / p2p) | Categorical | Decision variable |

**Excluded (leakage):** `rules_mapped`, `field_mappings`, `tokens`, `cost`, `clean_count`,
`quarantine_count`, actual accuracy — all are *outputs* of running the pipeline.

## Three candidate algorithms
1. **Ridge regression** (`alpha=1.0`) — regularised linear model. Interpretable. Preferred on small data.
2. **Random Forest** (`n_estimators=300, max_depth=6, min_samples_leaf=3`) — non-parametric, handles
   non-linearity and feature interactions natively.
3. **Gradient Boosting** (`n_estimators=200, max_depth=3, lr=0.05`) — typically strongest on tabular,
   but prone to overfit on small datasets.

## Validation: leave-one-dataset-out (LOGO) cross-validation
Groups: `base_supplier` (8 groups). Each fold holds out all batches from one supplier and trains on
the remaining 7. This prevents any batch from the held-out supplier leaking into training — the
strictest possible leakage control given the data structure.

**Evaluation at the fold level:**
- Aggregate predicted scores within the held-out group by (model, pattern) (mean over years).
- `argmax` of aggregated predictions = the selector's recommendation for that dataset.
- Compare to `argmax` of actual weighted accuracy = oracle recommendation.
- **Top-1 selection accuracy** = fraction of folds where the two match.
- **Regret** = oracle accuracy − accuracy of the chosen combo.
- **MAE / R²** on raw predictions (reported but secondary — point quality ≠ selection quality).

## Target variables
Both targets were evaluated:
- `weighted_accuracy` — primary (data-quality focus).
- `utility = 1.0·norm(acc) − 0.2·norm(cost) − 0.1·norm(duration)` — cost-aware secondary.

Final selector trained on `weighted_accuracy` (user decision: select on accuracy, report utility
as additional analysis).

## Limitations
- 8 LOGO folds → high variance; treat absolute top-1 numbers as indicative, not statistically precise.
- Single trial per (dataset, model, pattern) → regressor cannot distinguish signal from noise within a fold.
- Features are sample-derived proxies, not ground-truth dataset characteristics.
