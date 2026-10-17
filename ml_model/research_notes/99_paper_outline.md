# Research Paper Outline — ESU Adaptive Multi-Agent Financial Data Pipeline
# AI Model & Communication Pattern Selection Study

**Date:** 2026-10-16 · **Author:** Hasitha Gamage
**Source notes:** 01_features, 02_model_analysis, 03_pattern_analysis, 04_selection_training, 05_selection_results, 03_deployment

---

## Abstract (draft)

Financial data pipelines face a configuration challenge: choosing which large language model and
agent communication pattern to use for automated rule discovery affects data quality, cost, and
throughput in ways that depend on the supplier's file characteristics. We present an empirical study
of an adaptive multi-agent pipeline applied to 8 supplier datasets across three LLM backends
(gpt-oss-20b, gpt-oss-120b, qwen3.8-27b) and three communication patterns (pipeline, centralized
planner, peer-to-peer), yielding 72 combinations and 423 batch-level observations. We show that
(a) the cheaper model (gpt-oss-20b, $0.21/run) outperforms the larger model overall (weighted
accuracy 60% vs 35%); (b) the optimal pattern is model-dependent; (c) a lightweight Ridge
regression selector trained on pre-run file features recommends the correct combination for 5 of
8 held-out datasets (top-1 accuracy 0.625, 5.6× above chance), validating the predict-then-rank
approach on a small-N regime where tree methods fail. These results challenge the assumption that
larger, more expensive models produce better data-quality pipelines and motivate deployable model
selection ahead of ingestion.

---

## 1. Introduction

### 1.1 Context
Automated financial data pipelines rely on LLM-based agents to discover validation and transformation
rules from raw supplier files. The choice of LLM and multi-agent communication architecture is
typically made ad hoc, yet it significantly influences downstream data quality, latency, and API cost.

### 1.2 Research Questions
- **RQ1:** Which AI model produces the highest data-quality output, overall and conditioned on data volume and data-issues rate?
- **RQ2:** Which agent communication pattern produces the highest data-quality output, and does the pattern effect depend on the model?
- **RQ3:** Can a machine learning selector, trained on pre-run file features, recommend the best (model, pattern) combination for a new supplier file? Which ML algorithm is most effective for this task?

### 1.3 Contributions
1. First empirical comparison of 3 LLM backends × 3 communication patterns on a financial data quality pipeline over 8 real supplier datasets.
2. Evidence that smaller/cheaper LLMs can outperform larger models on rule-mapping tasks.
3. A predict-then-rank ML selector with validated top-1 accuracy, deployable as a pre-ingestion recommendation service.

---

## 2. System Architecture

_(Refer to the architecture diagram and CLAUDE.md for full detail.)_

### 2.1 Pipeline zones
- **Bronze:** File Manager (file upload, CSV normalisation)
- **Silver:** Data Processor (validation + transformation orchestration), Multi-Agent Module (AI-assisted rule discovery)
- **Gold:** Financial API (normalised records)

### 2.2 Multi-Agent Module
Four agents per ingestion run:
- **SchemaAgent:** reads CSV headers, creates supplier-specific tables (no LLM call — pandas-based).
- **RuleDiscoveryAgent:** fetches available validation/transformation rules from the Silver zone APIs.
- **RuleMapperAgent:** uses LLM reasoning to decide which rules apply to which fields.
- **RuleWriterAgent:** persists rule associations and field mappings to the database.

### 2.3 Communication patterns
| Pattern | Description |
|---|---|
| `pipeline` | Agents run sequentially; each passes its full output to the next. |
| `centralized_planner` | A planner agent receives the brief and delegates sub-tasks to specialist agents. |
| `peer_to_peer` | Agents communicate directly; each reviews and validates others' decisions before writing. |

### 2.4 LLM backends
| Model | Provider | Input / Output (per 1M tokens) |
|---|---|---|
| gpt-oss-20b | Groq | $0.075 / $0.30 |
| gpt-oss-120b | Groq | $0.15 / $0.60 |
| qwen3.8-27b | Groq | $0.80 / $4.00 |

---

## 3. Experimental Design

### 3.1 Datasets
8 base supplier datasets (see `research_export/accuracy_by_combo.csv` for supplier_code list).
Formats: CSV, XML, XLSX, PDF, JPG. Characteristics range from clean structured CSV to OCR-extracted
image data (`snapshotdb`). Three annual batches per dataset yield 24 base combinations × 9
model-pattern combos = 72 combos, ~423 batch-level observations.

### 3.2 Ground truth and confusion-matrix definition
Each dataset has an `expected_error_rate` (the fraction of records expected to be erroneous).
Ground truth is rate-level, not record-level:
```
expected_errors = round(expected_error_rate × total_records)
TP = min(quarantined, expected_errors)
FP = max(0, quarantined − expected_errors)
FN = max(0, expected_errors − quarantined)
TN = max(0, total_clean − FP)
weighted_accuracy = (TP + TN) / (TP + TN + 2·FN + FP)
```
> **Caveat:** this is a *calibration* measure — it captures how closely the AI-driven quarantine
> volume tracks the expected error budget, not per-record correctness. This is stated explicitly in
> all results to avoid overstatement.

### 3.3 AI execution logging
Every run logged to `ai_execution_log`: tokens_in, tokens_out, cost_usd, duration_ms, rules_mapped,
rules_created, field_mappings per (supplier × batch × model × pattern).

---

## 4. Results

### 4.1 RQ1 — Best AI model (→ Note 02)

**Overall:** gpt-oss-20b is best (weighted acc 0.601 vs 0.352 gpt-oss-120b vs 0.238 qwen).

**Conditioned:**
- Low/medium volume: gpt-oss-20b dominates.
- **High volume: gpt-oss-120b wins (0.68)** — motivating a selector.
- Data-issues: gpt-oss-20b dominant except medium-issues stratum (gpt-oss-120b: 0.51).

**Cost–quality finding:** gpt-oss-20b costs $0.21/run; gpt-oss-120b $0.48; qwen $2.05.
The cheapest model delivers the best quality. Larger LLMs produced more rules (19.3 avg vs 12.0)
but over-specification reduced precision without improving accuracy.

### 4.2 RQ2 — Best communication pattern (→ Note 03)

**Overall:** p2p (0.433) > planner (0.384) > pipeline (0.373) — smaller spread than model effect.

**Key interaction:** the optimal pattern depends on the model:
- gpt-oss-20b: best with p2p (0.663).
- gpt-oss-120b: best with planner (0.680).
- qwen: uniformly poor; pattern choice doesn't matter.

**Pipeline characteristic:** maps the most rules and has the highest recall, but also the lowest
precision/accuracy. It is the most aggressive configuration, not the most accurate.

### 4.3 RQ3 — ML selection model (→ Notes 04, 05)

**Method:** predict-then-rank with Ridge regression, validated by leave-one-dataset-out CV (8 folds).

**Results:**
| Algorithm | Top-1 selection acc | Mean regret |
|---|---|---|
| **Ridge** | **0.625** | **0.113** |
| GradientBoosting | 0.375 | 0.257 |
| RandomForest | 0.250 | 0.337 |

Ridge achieves 5.6× better-than-chance selection and 1.67× better than the "always pick
gpt-oss-20b + p2p" heuristic. Tree methods overfit the 8-group structure.

**Feature signal:** file type (XML, JPG, PDF positive; XLSX negative) and model identity dominate.
Non-tabular formats benefit most from AI rule mapping; structured tabular formats need it least.

**R² ≈ 0 is expected:** point-prediction quality is near zero across all algorithms on 8 groups.
Selection quality (top-1 acc, regret) is the correct headline metric for predict-then-rank.

---

## 5. Deployment: Pre-Ingestion Recommendation (→ Note 03_deployment)

`scripts/recommend.py <sample_file>` profiles a new file with sample-derivable features (no pipeline
run required), scores all 9 candidates, and returns the recommended (model, pattern) pair plus the
full ranked table. Also available as `POST /api/v1/recommend` in the Multi-Agent Module.

Demo: clean CSV (small volume) → recommends gpt-oss-20b + p2p, matching the descriptive finding.

---

## 6. Discussion

### 6.1 Model size vs task fit
The gpt-oss-20b result challenges the default assumption that bigger models produce better outcomes.
Rule-mapping from a financial CSV requires *targeted, constrained* reasoning (find relevant rules,
do not over-specify). The larger 120b model's broader rule generation actually hurt precision.
This aligns with results in adjacent literature showing that task-appropriate model scale, not raw
capability, drives performance.

### 6.2 Why Ridge beats tree methods here
The small-N regime (8 datasets) is the key factor. Random Forest and Gradient Boosting have
sufficient capacity to memorise training-group patterns but generalise poorly. Ridge's L2
regularisation forces a smooth linear fit that transfers. This is the classic bias-variance trade-off
at small N and is an important methodological caveat: results might change substantially if more
datasets were available.

### 6.3 Implications for adaptive pipeline design
The conditional analysis (§4.1, §4.2) shows that no single (model, pattern) configuration
dominates across all conditions — the high-volume regime favours a different model than the
low/medium-volume regime. This directly motivates deploying the ML selector as a pre-ingestion
step rather than hardcoding a configuration.

### 6.4 Over-quarantining as the dominant failure mode
Precision is low (0.10–0.19) across all models because every model quarantines more than the
expected error budget. LLM-derived rule sets are conservative — they protect data quality (high
recall) at the cost of throughput. For operational use, a post-processing threshold on quarantine
volume could be tuned per supplier to balance these.

---

## 7. Limitations

_(All limitations are already captured in individual research notes; summarised here.)_

1. **Rate-level ground truth** — accuracy is calibration to an expected error *volume*, not per-record correctness. External validity to record-level accuracy is not established.
2. **8 datasets** — small N; wide CV variance; Ridge coefficients are directionally interpretable but not precisely estimated. Treat all numbers as indicative.
3. **Volume range capped at ~10K rows** (sampled data). The high-volume stratum conclusion needs validation at 100K+ rows.
4. **Single trial per combo** — no variance estimate within (dataset, model, pattern).
5. **snapshotdb (image/OCR)** — degenerate case that inflates FP uniformly. Excluding it is a recommended robustness check.
6. **qwen instability** — 18/141 Phase-A failures recovered from other batch years; rule sets may be less stable than the other models.
7. **No per-agent metrics** — all logging is at the orchestrator level (one row per run, not per agent). Per-agent model selection is deferred to a future study with per-agent instrumentation.

---

## 8. Future Work (Phase 5)

1. **Per-agent model selection.** Requires per-agent execution logging (each agent logs its own tokens/cost/outcome) and mixed-model experiments where agents in the same run use different models.
2. **Large-volume validation.** Run 3 models × 3 patterns on generated data (250K–1M rows) to confirm the high-volume finding.
3. **Repeated trials.** Run a subset of combos ×3 to estimate trial-level variance.
4. **Threshold tuning.** Post-processing quarantine volume threshold per supplier/domain to improve precision without sacrificing recall.

---

## References

_(To be filled with relevant LLM, multi-agent, and data-quality pipeline literature.)_

---

## Appendix A — Reproduce
```bash
# In ml_model/ with venv active:
.venv/bin/python scripts/01_build_training_table.py   # -> data/training_table.csv
.venv/bin/python scripts/02_analysis_and_models.py    # -> descriptive + models + cv_results
.venv/bin/python scripts/03_export_dashboard_json.py  # -> data/ml_results.json + frontend copy
.venv/bin/python scripts/recommend.py <sample.csv>    # -> recommendation for a new file
```

## Appendix B — Key files
| File | Contents |
|---|---|
| `data/training_table.csv` | 423-row training table (one row per batch × model × pattern) |
| `data/descriptive_best_model.csv` | Overall model ranking |
| `data/descriptive_best_pattern.csv` | Overall pattern ranking |
| `data/descriptive_conditioned.csv` | Conditioned best model/pattern by volume & issues strata |
| `models/selector_best.pkl` | Fitted Ridge selector (trained on all 423 rows) |
| `models/cv_results.csv` | LOGO CV results for all 3 algorithms × 2 targets |
| `models/feature_importance.csv` | Ridge coefficients |
| `research_export/accuracy_by_combo.csv` | Full per-combo accuracy + AI metrics (72 rows) |
| `research_export/README.md` | Paste-ready results section with key observations |
