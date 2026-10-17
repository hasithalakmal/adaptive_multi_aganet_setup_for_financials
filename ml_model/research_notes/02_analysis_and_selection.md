# Research Note 02 — Descriptive Analysis + Selection Model

**Phases:** 2 & 3 · **Date:** 2026-10-16 · **Script:** `scripts/02_analysis_and_models.py`
**Artifacts:** `data/descriptive_*.csv`, `models/cv_results.csv`, `models/feature_importance.csv`, `models/selector_best.pkl`

## Phase 2 — Which model / pattern is best? (Q1, Q2)

### Overall (mean weighted accuracy, per-batch)
| Rank | Model | Acc | | Pattern | Acc |
|---|---|---|---|---|---|
| 1 | **gptoss-20b** | **0.601** | | **p2p** | **0.433** |
| 2 | gptoss-120b | 0.352 | | planner | 0.384 |
| 3 | qwen | 0.238 | | pipeline | 0.373 |

### Conditioned — the key finding (supports building a selector)
| Dimension | Stratum | Best model | Best pattern |
|---|---|---|---|
| Volume | low | gptoss-20b (0.69) | p2p |
| Volume | med | gptoss-20b (0.49) | p2p |
| **Volume** | **high** | **gptoss-120b (0.68)** | **pipeline (0.53)** |
| Data-issues | low | gptoss-20b (0.69) | p2p (0.60) |
| Data-issues | med | gptoss-120b (0.51) | planner |
| Data-issues | high | gptoss-20b (0.62) | p2p |

**Observation:** the best choice is **not constant** — `gptoss-20b` + `p2p` dominates at low/medium
volume, but at **high volume `gptoss-120b` + `pipeline` wins**. This conditional structure is exactly
what motivates a *selection* model rather than a fixed recommendation.

## Phase 3 — Selection model (Q3)

**Design:** predict-then-rank. A regressor predicts `weighted_accuracy` from
`[file_type, volume, n_columns, data-quality proxies, model, pattern]`; at inference we score all
9 (model×pattern) candidates for a file and pick the argmax. Validated with **leave-one-dataset-out
CV** (8 folds, grouped by base supplier — no supplier spans train/test).

### Results (accuracy target)
| Algorithm | Top-1 selection acc | Mean regret | Pred MAE | Pred R² |
|---|---|---|---|---|
| **Ridge (linear)** | **0.625** | **0.113** | 0.312 | −0.04 |
| GradientBoosting | 0.375 | 0.257 | 0.343 | −0.34 |
| RandomForest | 0.250 | 0.337 | 0.356 | −0.39 |

**Chosen algorithm: Ridge regression** — picks the oracle-best combo for **5 of 8** held-out
datasets (top-1 = 0.625) with low regret (0.11 accuracy lost vs oracle). Random choice among 9
candidates ≈ 0.11 top-1, so Ridge is ~5.6× better than chance.

### Key decisions & rationale
1. **Linear beats trees here — and that's expected.** With only 8 dataset-groups, Random Forest /
   Gradient Boosting overfit; Ridge's regularisation generalises better. Reported honestly as a
   small-data result.
2. **Point prediction is weak (R²≈0) but ranking is strong (top-1 0.625).** The regressor cannot
   predict *absolute* accuracy well, yet its *relative ordering* of candidates is good enough to
   select correctly — which is all the predict-then-rank objective needs. This distinction is a
   core methodological point for the paper.
3. **Top-1 selection accuracy + regret are the headline metrics** (not R²), because the task is
   decision quality, not value estimation.
4. **Feature signal (Ridge coefficients):** `file_type` (XML/JPG/PDF), the `gptoss` model indicator,
   and `pct_empty` / `volume` are the strongest predictors — consistent with the conditioned findings.

### Targets
Both pure `weighted_accuracy` and the cost-aware `utility` were modelled; Ridge gave identical top-1
(0.625) on both. Final selector trained on the accuracy target (per decision), with utility available
as a secondary ranking.

## Limitations
- 8 groups → wide CV variance; treat absolute numbers as indicative.
- Negative R² — do not use predicted accuracy as a calibrated estimate; use only for ranking.
- snapshotdb (degenerate OCR) included; re-running with it excluded is a suggested robustness check.
