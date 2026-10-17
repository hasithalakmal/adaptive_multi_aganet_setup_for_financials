# Research Note 02 — Best AI Model Analysis (RQ1)

**Phase:** 2 · **Date:** 2026-10-16 · **Script:** `scripts/02_analysis_and_models.py`
**Artifacts:** `data/descriptive_best_model.csv`, `data/descriptive_conditioned.csv`

## Objective
Answer **RQ1**: Which AI model produces the best data-quality outcome overall and under specific
conditions (high data volume, high data-issues rate)?

## Method
- **Unit of analysis:** per-batch row (423 rows, one per dataset × year × model × pattern).
- **Metric:** `weighted_accuracy` = (TP+TN) / (TP+TN+2·FN+FP) — penalises missed errors (FN) 2×,
  reflecting the data-quality context where passing a bad record downstream is worse than
  over-quarantining a good one.
- **Overall ranking:** macro-average `weighted_accuracy` per model across all batches.
- **Conditioned ranking (stratified):** split batches into volume tertiles (low/med/high) and
  data-issue tertiles (low/med/high) using rank-based cut to handle the discrete volume distribution
  {453, 2000, 10000}. Report best model per stratum.
- **Interaction analysis:** Ridge regression `weighted_accuracy ~ features + model + pattern` coefficients
  give the partial contribution of each model after controlling for dataset properties (see Note 04).

## Results

### Overall (macro-average weighted accuracy per batch)
| Rank | Model | Weighted acc |
|---|---|---|
| 1 | **gpt-oss-20b** | **0.601** |
| 2 | gpt-oss-120b | 0.352 |
| 3 | qwen3.8-27b | 0.238 |

**gpt-oss-20b** is the best overall model by a wide margin (0.601 vs 0.352 and 0.238).

### Conditioned — volume stratification
| Volume stratum | Best model | Weighted acc |
|---|---|---|
| Low | gpt-oss-20b | 0.69 |
| Medium | gpt-oss-20b | 0.49 |
| **High** | **gpt-oss-120b** | **0.68** |

At **high volume** the larger `gpt-oss-120b` overtakes the default winner. This is the key
conditional finding supporting a selection model rather than a fixed rule.

### Conditioned — data-issues stratification
| Issues stratum | Best model | Weighted acc |
|---|---|---|
| Low | gpt-oss-20b | 0.69 |
| Medium | gpt-oss-120b | 0.51 |
| High | gpt-oss-20b | 0.62 |

### Feature-level observations
- `ft_XML`, `ft_JPG`, `ft_PDF` have the strongest positive Ridge coefficients — non-CSV formats
  benefit more from AI-assisted rule mapping (fewer clear structural patterns for the agents).
- The `m_gptoss` indicator is the second-strongest predictor after file type.
- `m_qwen` has the most negative coefficient (−0.16), confirming its poor fit for this task.

## Key decisions & rationale
1. **Weighted accuracy selected over simple accuracy.** In financial data quality, a missed error
   (FN) that reaches the gold zone is more costly than an unnecessary quarantine (FP). Weighting
   FN×2 encodes this asymmetry. All model rankings are directionally the same under simple accuracy.
2. **Rate-calibrated TP/FP/FN/TN, not record-level.** Ground truth is a per-dataset expected error
   *rate*, not per-record labels. Numbers measure how closely the quarantine volume tracks the
   expected error budget — a calibration signal, not a classifier.
3. **snapshotdb included in the per-batch analysis** (it inflates FP uniformly across models; relative rankings are unaffected). The research paper should flag this as a known degenerate case.

## Limitations
- 8 datasets; volume range capped at 10K rows (sampled data); large-volume regime not represented.
- Single trial per combo — no confidence intervals.
- Cost not a factor here; see `accuracy_by_model.csv` in `research_export/` for cost comparison.
