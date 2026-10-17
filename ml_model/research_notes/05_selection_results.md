# Research Note 05 — Selection Model: Results & Chosen Algorithm (RQ3)

**Phase:** 3 · **Date:** 2026-10-16
**Artifacts:** `models/cv_results.csv`, `models/selector_best.pkl`, `models/feature_importance.csv`

## Results

### Cross-validation comparison (weighted_accuracy target)
| Algorithm | Top-1 selection acc | Mean regret | Pred MAE | Pred R² |
|---|---|---|---|---|
| **Ridge** | **0.625** | **0.113** | 0.312 | −0.04 |
| GradientBoosting | 0.375 | 0.257 | 0.343 | −0.34 |
| RandomForest | 0.250 | 0.337 | 0.356 | −0.39 |

### Cross-validation comparison (utility target — secondary)
| Algorithm | Top-1 selection acc | Mean regret |
|---|---|---|
| **Ridge** | **0.625** | 0.113 |
| GradientBoosting | 0.250 | 0.153 |
| RandomForest | 0.250 | 0.336 |

**Ridge is the clear winner on both targets.**

## Chosen algorithm: Ridge regression

**Top-1 selection accuracy = 0.625** (5 of 8 held-out datasets predicted correctly).
**Mean regret = 0.113** (average accuracy lost vs oracle on all 8 held-out datasets).

Compared to a random selector (uniform over 9 candidates ≈ 11.1% top-1), Ridge achieves **5.6×
better-than-chance** selection. Compared to the global-best heuristic (always pick
gpt-oss-20b + p2p ≈ 0.375 top-1), Ridge is **1.67× better**.

## Why Ridge beats the tree models here
With 8 training groups and 18 features, tree models have enough capacity to memorise individual
dataset patterns and no capacity to generalise. Ridge's regularisation (`alpha=1.0`) forces it to
find the *smoothest* linear relationship over all batches — exactly what is needed when the training
signal is small.

The result is consistent with the bias-variance trade-off at small N: high-variance models (trees)
collapse to near-random selection; low-variance models (Ridge) generalise despite weak signal.

## R² vs selection quality: a key methodological point
Pred R² is near zero (−0.04 for Ridge) across all algorithms. This does **not** mean the selector
is useless. The task is *ranking*, not *value estimation*. A regressor that perfectly ranks 9
candidates within every test fold would still show R² ≈ 0 if its absolute scale is wrong. For
predict-then-rank, **Top-1 selection accuracy and regret are the correct headline metrics**.

## Feature importance (Ridge coefficients, largest magnitude first)
| Feature | Coef | Interpretation |
|---|---|---|
| ft_XML | +0.314 | XML files benefit most from AI rule mapping |
| m_gptoss | +0.202 | gpt-oss-20b has a strong positive partial effect |
| pct_empty | +0.146 | More empty cells → AI-assisted rules help more |
| ft_JPG | +0.131 | Image/OCR files (non-tabular) need AI most |
| volume | +0.075 | Larger files marginally benefit more |
| ft_PDF | +0.068 | PDF files similar to JPG |
| estimated_error_rate | +0.038 | Higher data-issues files gain from AI mapping |
| p_p2p | +0.036 | p2p has slight positive partial |
| ft_XLSX | −0.315 | Structured Excel files need least AI assistance |
| m_qwen | −0.158 | qwen has a strong negative partial effect |

**Key insight:** file type and model identity are the dominant signals. This is interpretable —
structured formats (XLSX, CSV) already have clean schemas that rule-mapping agents add less value to,
while non-tabular formats (XML, JPG, PDF) rely most heavily on LLM reasoning.

## Deployment
Fitted Ridge model serialised to `models/selector_best.pkl` (trained on all 423 rows).
Inference via `scripts/recommend.py <sample_file>` or `POST /api/v1/recommend` in the
Multi-Agent Module.

## Limitations
- 8 folds → wide confidence interval on 0.625; the true top-1 accuracy is somewhere in a broad range.
- Regret = 0.113 means on average we lose ~11 pp weighted accuracy vs oracle — non-trivial but still
  much better than the worst combo (qwen + planner, regret ~50 pp).
- A holdout on data *not* in this study (new supplier types, different file formats) is needed to
  confirm external validity.
