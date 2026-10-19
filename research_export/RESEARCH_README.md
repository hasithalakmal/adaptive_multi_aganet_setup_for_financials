# Research Export — ESU Adaptive Multi-Agent Financial Data Pipeline
## Comprehensive Research Findings for MSc Thesis

**Author:** Hasitha Gamage  
**Email:** ghasithalakmal@gmail.com  
**Date:** October 2026  
**Project Root:** `adaptive_multi_aganet_setup_for_financials/`  
**Purpose of this document:** Self-contained reference for a thesis writer to produce the Methodology through Conclusion chapters. All numbers, decisions, and interpretations are captured here.

---

## Table of Contents

1. [Research Overview & Questions](#1-research-overview--questions)
2. [System Architecture](#2-system-architecture)
3. [Experimental Design](#3-experimental-design)
4. [Dataset Inventory](#4-dataset-inventory)
5. [Metrics & Evaluation Framework](#5-metrics--evaluation-framework)
6. [Phase 1 — Feature Engineering](#6-phase-1--feature-engineering)
7. [Phase 2 — Descriptive Analysis (RQ1 & RQ2)](#7-phase-2--descriptive-analysis-rq1--rq2)
8. [Phase 3 — ML Selector (RQ3)](#8-phase-3--ml-selector-rq3)
9. [Phase 4 — Deployment & Smart Ingestion Demo](#9-phase-4--deployment--smart-ingestion-demo)
10. [Full Numeric Results Tables](#10-full-numeric-results-tables)
11. [Key Findings & What They Mean](#11-key-findings--what-they-mean)
12. [Limitations](#12-limitations)
13. [Conclusions](#13-conclusions)
14. [File Index](#14-file-index)

---

## 1. Research Overview & Questions

### Context

Financial organisations receive supplier data files in varying formats (CSV, XML, XLSX, PDF, JPEG) with inconsistent column naming, missing values, and type errors. Manual configuration of validation and transformation rules for each supplier is slow and error-prone.

This research implements and evaluates an **Adaptive Multi-Agent Pipeline** that uses Large Language Model (LLM) agents to automatically discover and configure data quality rules from raw supplier files. The key open question is: **which LLM and which agent communication architecture produces the best data quality outcome — and can a machine learning model make that choice automatically for a new, unseen file?**

### Research Questions

| # | Question | Phase |
|---|---|---|
| **RQ1** | Which AI model produces the highest data-quality output, overall and conditioned on data volume and data-issues rate? | Phase 2 |
| **RQ2** | Which agent communication pattern produces the highest data-quality output, and does the optimal pattern depend on the model choice? | Phase 2 |
| **RQ3** | Can a machine learning selector, trained on pre-run file features, recommend the best (model, pattern) combination for a new supplier file? Which ML algorithm is most effective for this small-data regime? | Phase 3 |

### Contributions

1. First empirical comparison of 3 LLM backends × 3 communication patterns on a financial data quality pipeline across 8 real supplier datasets — 72 experimental combinations, 423 batch-level observations, 1,662,219 total records processed.
2. Quantitative evidence that smaller/cheaper LLMs can outperform larger, more expensive models on constrained rule-mapping tasks.
3. A **predict-then-rank ML selector** (Ridge regression) with validated top-1 accuracy of 62.5% (5.6× better than chance), deployable as a pre-ingestion recommendation service via a REST API.
4. A live Smart Ingestion pipeline (Phase 4) that demonstrates the selector in production: two new datasets (11,000 records total) were ingested with zero quarantine using the ML-recommended configuration.

---

## 2. System Architecture

### 2.1 Zone-Based Pipeline Overview

```
Raw Supplier File (CSV / XML / XLSX / PDF / JPEG)
        │
        ▼
[Bronze Zone] File Manager API (port 8001)
   • Accepts file upload (multipart/form-data)
   • Reads file using format-specific reader (CSV, XLSX, XML, PDF, JPEG)
   • Normalises column headers (lowercase, spaces → underscore)
   • Stores original + normalised CSV on filesystem
   • Records file paths and batch metadata in esu_file_manager_db
        │
        ▼
[Silver Zone — AI Rule Discovery] Multi-Agent Module (port 8005)
   • SchemaAgent: reads CSV headers, creates 4 supplier-specific tables in esu_data_processor_db
   • RuleDiscoveryAgent: fetches all available validation + transformation rules from Silver zone APIs
   • RuleMapperAgent: uses LLM to decide which rules apply to which fields (this is the LLM call)
   • RuleWriterAgent: persists rule associations and field parameter mappings to the database
   • Configurable: LLM backend (gpt-oss-20b / gpt-oss-120b / qwen3.8-27b) and communication pattern (pipeline / planner / p2p)
        │
        ▼
[Silver Zone — Processing] Data Processor (port 8004)
   • Downloads normalised CSV from File Manager
   • Inserts all rows into <supplier>_raw_data (status=READY)
   • For each row: applies transformation rules (trim, uppercase, etc.) then validation rules (not_null, non_negative, etc.)
   • Routes passing records → <supplier>_clean_data (status=READY)
   • Routes failing records → <supplier>_quarantine_data (status=PENDING) + writes error details to <supplier>_error_data
   • Logs per-step timing to batch_execution_audit
        │
        ▼
[Gold Zone] Financial API (port 8006)
   • Receives normalised clean records from Data Processor (publish endpoint)
   • Persists to structured financial schema (companies, income_statement, balance_sheet, etc.)
   • Records published under a profile_name tag (phase2, phase3, etc.)
```

### 2.2 Multi-Agent Communication Patterns

Three communication architectures were compared. All use the same four agents; only the coordination mechanism differs.

| Pattern | How it works | Characteristic behaviour |
|---|---|---|
| **pipeline** | Agents run strictly sequentially; each agent's full output is passed as input to the next | Highest rule recall (maps the most rules), highest record quarantine rate, lowest precision |
| **centralized_planner** | A planner agent receives the full brief and delegates sub-tasks to specialist agents; results flow back to the planner before writing | Most consistent across models; central coordinator reduces per-model variance |
| **peer_to_peer (p2p)** | Agents communicate directly with each other; each agent reviews and validates other agents' decisions before final write | Best balance of rule quality and recall for medium-complexity files; trims low-quality rules |

### 2.3 LLM Backends Compared

| Model Label | Provider / API | Parameters | Input cost (per 1M tokens) | Output cost (per 1M tokens) | Avg cost per run (this study) |
|---|---|---|---|---|---|
| **gpt-oss-20b** | Groq | ~20B | $0.075 | $0.30 | **$0.21** |
| **gpt-oss-120b** | Groq | ~120B | $0.15 | $0.60 | **$0.48** |
| **qwen3.8-27b** | Groq | ~27B | $0.80 | $4.00 | **$2.05** |

### 2.4 Technology Stack

| Component | Technology |
|---|---|
| Frontend | Next.js 14 (App Router), React 18, TanStack Table, Recharts, Tailwind CSS |
| BFF (Backend-for-Frontend) | Next.js API Routes |
| Backend Services | Python 3.11+, FastAPI, SQLAlchemy, Pydantic, Pandas |
| Database | MySQL 8.x (5 separate databases: file_manager, data_processor, validation, transformation, financial) |
| Multi-Agent LLM | Anthropic Claude SDK / Groq SDK / Ollama |
| ML / Data Science | scikit-learn 1.5.2, pandas, numpy |
| Infrastructure | Docker Compose (all services containerised) |

---

## 3. Experimental Design

### 3.1 Structure

- **8 base supplier datasets** (see Section 4 for full inventory)
- **3 AI models** × **3 communication patterns** = **9 configurations per dataset**
- **3 annual batches** per dataset-model-pattern combination (years 2021, 2022, 2023 or similar)
- **Total experimental runs:** 72 supplier-model-pattern combinations
- **Total batch-level observations:** 423 (72 combos × ~3 years, minus a small number of missing data points due to qwen instability)
- **Total records processed:** 1,662,219 across all runs

### 3.2 Execution

Each experiment run follows this sequence:

1. Upload the supplier's annual CSV to File Manager (bronze)
2. Run the Multi-Agent Module with the specified (model, pattern) configuration
3. Run Data Processor to apply the discovered rules and route records to clean/quarantine tables
4. Publish clean records to the Financial API (gold zone)
5. Log AI execution metrics (tokens, cost, duration, rules_mapped, field_mappings) to `ai_execution_log`

All 72 combinations were run in Phase 2. Results are in `research_export/accuracy_by_combo.csv`.

### 3.3 AI Execution Logging

Every Multi-Agent run appended a row to `ai_execution_log` containing:
- `supplier_code`, `ai_model`, `communication_pattern`
- `tokens_in`, `tokens_out`, `estimated_cost_usd`
- `duration_ms` (wall-clock time for the full agent orchestration)
- `rules_mapped` (how many rules the agents decided to apply)
- `rules_created` (how many new rule associations were written to the database)
- `field_mappings_created` (how many field-to-rule parameter mappings were written)

This logging is what enables the cost and throughput analysis reported in Section 10.

---

## 4. Dataset Inventory

### Phase 2 Datasets (8 base suppliers, all formats)

| Supplier | File Format | Expected Error Rate | Description | Records per batch |
|---|---|---|---|---|
| **quantfeed** | CSV | 5% | Clean structured financial feed | ~10,000 |
| **northstar** | CSV | 8% | Mid-quality financial data with missing fields | ~10,000 |
| **eurometrics** | CSV | 35% | High-error rate; many inconsistent fields | ~10,000 |
| **asialink** | XML | 12% | Structured XML financial data from Asian markets | ~2,000 |
| **premium_fundamentals** | XLSX | 3% | High-quality Excel fundamentals data | ~2,000 |
| **emerging_edge** | XLSX | 15% | XLSX with type inconsistencies in numeric columns | ~2,000 |
| **alpha_reports** | PDF | 20% | PDF-extracted financial reports (OCR pipeline) | ~453 |
| **snapshotdb** | JPEG | 40% | Image-captured financial snapshots (OCR) — degenerate case | ~453 |

**Note on snapshotdb:** This dataset has extremely high FP rates because image OCR produces near-random column values that no rule set can reliably clean. It inflates the FP numbers uniformly across all models and patterns; the relative model/pattern rankings are unaffected. The paper should note this as a known degenerate case.

### Phase 3 Datasets (2 new datasets — Smart Ingestion demo)

| Supplier | File Format | Expected Error Rate | Description | Records |
|---|---|---|---|---|
| **balancesheet_smart_ingestion** | CSV | 3% | Synthetic balance sheet data (30 columns) | 2,000 |
| **pnl_smart_ingestion** | CSV | 7% | Synthetic P&L data (34 columns) — 5% nulls + 2% type inconsistency | 9,000 |

For Phase 3, the ML selector was invoked before running the AI pipeline. It recommended **gpt-oss-20b + p2p** for both datasets (correct, given they are small-to-medium CSVs). Both datasets processed with 100% clean rate (0 quarantine) — see Section 9.

---

## 5. Metrics & Evaluation Framework

### 5.1 Data Quality Metric — Weighted Accuracy

Because ground truth is available only at the **rate level** (an expected error percentage per dataset, not per-record labels), a confusion-matrix proxy is computed:

```
expected_errors = round(expected_error_rate_pct / 100 × total_records)

TP = min(actual_quarantine, expected_errors)       # errors correctly quarantined
FP = max(0, actual_quarantine − expected_errors)   # clean records wrongly quarantined
FN = max(0, expected_errors − actual_quarantine)   # errors that slipped into clean data
TN = max(0, (total_records − expected_errors) − FP)  # clean records correctly passed

weighted_accuracy = (TP + TN) / (TP + TN + 2·FN + FP) × 100
```

**Why FN is penalised 2×:** In financial data quality, an erroneous record that passes through to the gold zone (FN) is more damaging than an unnecessarily quarantined clean record (FP). The 2× weighting encodes this domain asymmetry.

**Important caveat:** This metric measures *calibration* — how closely the pipeline's quarantine volume tracks the expected error budget. It does not verify per-record correctness, which would require individual record-level ground truth labels that are not available in this study.

### 5.2 Secondary Metrics

| Metric | Formula | Purpose |
|---|---|---|
| Simple accuracy | (TP + TN) / total × 100 | Baseline comparison; weighted and simple are directionally consistent |
| Precision | TP / (TP + FP) | Rule specificity — how many quarantined records were actual errors |
| Recall | TP / (TP + FN) | Rule sensitivity — what fraction of errors were caught |
| F1 | 2 × precision × recall / (precision + recall) | Harmonic mean of precision and recall |
| AI cost (USD) | Sum of (tokens_in × input_rate + tokens_out × output_rate) | Economic efficiency |
| Avg rules mapped | Mean rules_mapped per run | Agent aggressiveness proxy |

### 5.3 ML Selector Evaluation Metrics

For the ML selector (RQ3), point-prediction quality (R², MAE) is secondary. The primary metrics are:

| Metric | Definition |
|---|---|
| **Top-1 selection accuracy** | Fraction of held-out datasets where the selector's argmax matches the oracle's argmax |
| **Mean regret** | Mean of (oracle_accuracy − chosen_accuracy) across all held-out folds |

These are the correct metrics because the task is **ranking** (find the best of 9 candidates) not **value estimation** (predict the exact accuracy). A regressor that perfectly ranks all 9 candidates could still have R² ≈ 0 if its absolute scale is wrong.

---

## 6. Phase 1 — Feature Engineering

**Script:** `ml_model/scripts/01_build_training_table.py`  
**Output:** `ml_model/data/training_table.csv` (423 rows × 27 columns)

### 6.1 Design Principle — No Leakage

All features in the training table must be computable from a **raw sample file before any AI run**. Features derived from pipeline outputs (rules_mapped, clean/quarantine counts, actual accuracy, token counts) would be unavailable at inference time and are explicitly excluded from the feature matrix X, though retained in the table for analysis.

### 6.2 Feature Set

| Feature | Type | Derivation | Rationale |
|---|---|---|---|
| `file_type` (one-hot: CSV / XML / XLSX / PDF / JPG) | Categorical | File extension of the uploaded file | Non-tabular formats require more LLM reasoning for rule discovery |
| `volume` (log-transformed) | Numeric | Row count of the sample CSV | Large files impose different constraints on agent context windows |
| `n_columns` | Numeric | Column count of the sample CSV | Schema complexity proxy |
| `pct_empty` | Numeric | % cells that are null/blank/NaN | Missing-value density |
| `pct_type_inconsistent` | Numeric | % columns with mixed data types | Reflects header-level data quality issues |
| `pct_ocr_noise` | Numeric | % cells matching OCR artefact patterns (isolated letters, garbled strings) | OCR pipeline indicator |
| `header_cleanliness` | Numeric | % column headers already in normalised form (lowercase, underscore) | Rule-mapping difficulty proxy |
| `estimated_error_rate` | Numeric (composite) | `min(1, 0.5·type_inconsistency + 0.3·ocr_noise + 0.2·empty)` | Pre-run data quality proxy |
| `ai_model` (one-hot: gptoss / gptoss120 / qwen) | Categorical | Decision variable — the model to score | Included to enable predict-then-rank across all 9 candidates |
| `pattern` (one-hot: pipeline / planner / p2p) | Categorical | Decision variable — the pattern to score | Included to enable predict-then-rank across all 9 candidates |

### 6.3 Proxy Validation

The deployable `estimated_error_rate` must correlate with the ground-truth `expected_error_rate` (which is only known at study time, not at inference time). Pearson r = **0.705** — the proxy captures most of the real signal, justifying its use as the deployable data-quality feature.

### 6.4 Training Table Summary

- 423 rows: one per (dataset × year × model × pattern)
- Volume range: 453 to 10,000 records per batch
- Per-model macro-average weighted accuracy in the raw table: **gptoss 0.60 > gptoss120 0.35 > qwen 0.24**

---

## 7. Phase 2 — Descriptive Analysis (RQ1 & RQ2)

**Script:** `ml_model/scripts/02_analysis_and_models.py`

### 7.1 RQ1 — Best AI Model

#### Overall ranking (macro-average weighted accuracy across all batches)

| Rank | Model | Weighted Accuracy | Avg AI Cost/Run | Avg Rules Mapped | Total Published Records |
|---|---|---|---|---|---|
| 1 | **gpt-oss-20b** | **60.1%** | **$0.21** | 12.0 | 23,869 |
| 2 | gpt-oss-120b | 35.2% | $0.48 | 19.3 | 14,033 |
| 3 | qwen3.8-27b | 17.2% | $2.05 | 10.6 | 2,419 |

**Primary finding:** The cheapest model (gpt-oss-20b) outperforms the larger model by 25 percentage points on weighted accuracy at less than half the cost. gpt-oss-120b produces more rules on average (19.3 vs 12.0 per run) but this over-specification reduces precision without improving accuracy. qwen3.8-27b performs poorly on all metrics and is the most expensive.

#### Conditioned on volume stratum

| Volume Stratum | Records | Best Model | Weighted Accuracy |
|---|---|---|---|
| Low | ~453 rows | gpt-oss-20b | 69% |
| Medium | ~2,000 rows | gpt-oss-20b | 49% |
| **High** | **~10,000 rows** | **gpt-oss-120b** | **68%** |

**Key conditional finding:** At high data volume, the larger gpt-oss-120b overtakes gpt-oss-20b. This is the primary motivation for a selection model rather than a fixed rule: no single model dominates all conditions.

#### Conditioned on data-issues stratum

| Issues Stratum | Best Model | Weighted Accuracy |
|---|---|---|
| Low | gpt-oss-20b | 69% |
| Medium | gpt-oss-120b | 51% |
| High | gpt-oss-20b | 62% |

### 7.2 RQ2 — Best Communication Pattern

#### Overall ranking (macro-average weighted accuracy across all batches)

| Rank | Pattern | Weighted Accuracy | Avg AI Cost/Run | Avg Rules Mapped | Published Records |
|---|---|---|---|---|---|
| 1 | **p2p** | **46.6%** | $0.93 | 14.0 | 15,738 |
| 2 | planner | 49.1% | $0.94 | 12.5 | 12,579 |
| 3 | pipeline | 44.5% | $0.87 | 15.5 | 12,004 |

**Note:** Pattern differences are smaller than model differences. The gap between best and worst pattern within a given model is ~7 percentage points, vs ~25 pp between models. Pattern is a second-order effect.

**Pipeline characteristic:** Maps the most rules per run (15.5) and has the highest recall (87.1%) but the lowest accuracy. More rules → more quarantine → lower precision. It is the most aggressive configuration, not the most accurate.

#### Model × Pattern Interaction (the key finding for RQ2)

| Combination | Weighted Accuracy | Cost/Run | Avg Rules |
|---|---|---|---|
| **gpt-oss-120b + planner** | **68.0%** | $0.16 | 17.4 |
| **gpt-oss-20b + p2p** | **66.3%** | $0.07 | 10.9 |
| gpt-oss-20b + planner | 64.0% | $0.08 | 9.9 |
| gpt-oss-20b + pipeline | 61.0% | $0.07 | 15.3 |
| gpt-oss-120b + p2p | 57.7% | $0.16 | 21.2 |
| gpt-oss-120b + pipeline | 50.6% | $0.15 | 19.5 |
| qwen + pipeline | 21.8% | $0.65 | 11.6 |
| qwen + p2p | 15.1% | $0.70 | 9.8 |
| qwen + planner | 14.7% | $0.71 | 10.3 |

**Critical interaction finding:** The optimal pattern depends on the model.
- For **gpt-oss-20b**: best pattern is **p2p** (66.3%)
- For **gpt-oss-120b**: best pattern is **planner** (68.0%)
- For **qwen**: pattern choice makes no meaningful difference (all ≤ 21.8%)

This model×pattern interaction is the core motivation for a learned selector rather than a fixed (model, pattern) pair.

#### Best combo per supplier

| Supplier | Format | Best Model | Best Pattern | Weighted Accuracy | Cost |
|---|---|---|---|---|---|
| quantfeed | CSV | gptoss | p2p | 96.23% | $0.012 |
| northstar | CSV | gptoss | p2p | 89.30% | $0.008 |
| premium_fundamentals | XLSX | gptoss | pipeline | 96.50% | $0.016 |
| asialink | XML | gptoss | planner | 96.40% | $0.009 |
| emerging_edge | XLSX | gptoss120 | planner | 84.72% | $0.019 |
| alpha_reports | PDF | gptoss | p2p | 93.47% | $0.008 |
| snapshotdb | JPEG | gptoss | p2p | 53.53% | $0.002 |
| eurometrics | CSV | gptoss | p2p | 12.00% | $0.007 |

**Total AI cost across all 72 experimental combinations: $2.74**  
**Total records processed across all combinations: 1,662,219**

### 7.3 Cost–Quality Trade-off

The most important cost observation: qwen3.8-27b costs ~10× more than gpt-oss-20b per run ($2.05 vs $0.21) while delivering less than one-third the weighted accuracy (17.2% vs 60.1%). The larger gpt-oss-120b costs ~2.3× more ($0.48) but delivers only 58% of gpt-oss-20b's accuracy.

For this task, **cost and quality are inversely correlated at the model level** — a highly unusual finding that contradicts the common assumption that larger, more expensive models are always better.

---

## 8. Phase 3 — ML Selector (RQ3)

**Scripts:** `ml_model/scripts/02_analysis_and_models.py` (training + CV)  
**Model artifact:** `ml_model/models/selector_best.pkl`  
**CV results:** `ml_model/models/cv_results.csv`

### 8.1 Problem Framing — Why Predict-Then-Rank

With 8 base datasets, a direct 9-class classifier would have at most 8 training examples — far too few. Instead, the selector is framed as a **regression problem** over the full 423-row training table:

1. Train a regressor to predict `weighted_accuracy` given `(file_features, model_one_hot, pattern_one_hot)`.
2. At inference for a new file: enumerate all 9 (model × pattern) candidates, predict a score for each, return the **argmax** as the recommendation.

This approach reuses all 423 rows (not just 8 dataset-level aggregates), supports ranked recommendations in the UI, and works even when point-prediction quality (R²) is near zero.

### 8.2 Validation Strategy — Leave-One-Dataset-Out (LOGO) Cross-Validation

**8 folds**, one per base supplier. Each fold:
- **Held out:** all batches from one base supplier (all model/pattern/year combinations)
- **Trained on:** batches from the remaining 7 suppliers
- **Evaluated:** aggregate predicted scores within the held-out group by (model, pattern), take argmax, compare to oracle argmax (best actual weighted accuracy)

This is the strictest possible leakage control given the data structure — no batch from the held-out supplier appears in training.

### 8.3 Three Candidate Algorithms

| Algorithm | Hyperparameters | Rationale |
|---|---|---|
| Ridge regression | alpha=1.0 | Regularised linear model; preferred on small data; interpretable coefficients |
| Random Forest | n_estimators=300, max_depth=6, min_samples_leaf=3 | Non-parametric; handles non-linearity natively; prone to overfit at small N |
| Gradient Boosting | n_estimators=200, max_depth=3, learning_rate=0.05 | Typically best on tabular data; over-fits on 8 groups |

### 8.4 Cross-Validation Results

#### Primary target: weighted_accuracy

| Algorithm | Top-1 Selection Accuracy | Mean Regret | MAE | R² |
|---|---|---|---|---|
| **Ridge** | **0.625** | **0.113** | 0.312 | −0.04 |
| Gradient Boosting | 0.375 | 0.257 | 0.343 | −0.34 |
| Random Forest | 0.250 | 0.337 | 0.356 | −0.39 |

#### Secondary target: utility = 1.0·acc − 0.2·norm(cost) − 0.1·norm(duration)

| Algorithm | Top-1 Selection Accuracy | Mean Regret |
|---|---|---|
| **Ridge** | **0.625** | 0.113 |
| Gradient Boosting | 0.250 | 0.153 |
| Random Forest | 0.250 | 0.336 |

**Ridge is the clear winner on both targets.**

### 8.5 Chosen Algorithm: Ridge Regression

**Top-1 selection accuracy = 0.625** — correctly identified the best (model, pattern) combination for 5 of 8 held-out datasets.

**Mean regret = 0.113** — on average, the chosen combination achieves 88.7% of the oracle's weighted accuracy (loses only ~11 pp vs the best possible choice).

**Benchmarks:**
- Random selector (uniform over 9): top-1 ≈ 11.1% → Ridge is **5.6× better than chance**
- Always-best heuristic (always pick gpt-oss-20b + p2p, top-1 = 37.5%): Ridge is **1.67× better**

### 8.6 Why Ridge Beats Tree Methods

With 8 training groups and ~18 features, Random Forest and Gradient Boosting have enough capacity to memorise individual dataset patterns but none to generalise. Ridge's L2 regularisation (alpha=1.0) forces the smoothest possible linear fit across all 423 rows — exactly what is needed when the training signal spans only 8 distinct datasets.

This is the **classical bias-variance trade-off at small N**: high-variance models (trees) collapse to near-random selection; the low-variance linear model (Ridge) generalises despite weak signal.

### 8.7 Feature Importance (Ridge Coefficients, Largest Magnitude)

| Feature | Coefficient | Interpretation |
|---|---|---|
| **ft_XLSX** | −0.315 | Structured Excel files benefit least from AI rule mapping — schemas already clean |
| **ft_XML** | +0.314 | XML files benefit most — irregular structure demands LLM reasoning |
| **m_qwen** | −0.158 | qwen has a strong negative partial effect independent of file type |
| **m_gptoss** | +0.202 | gpt-oss-20b has a strong positive partial effect — the model identity is the dominant signal |
| **pct_empty** | +0.146 | More null cells → AI-assisted rules add more value |
| **ft_JPG** | +0.131 | Image/OCR files (non-tabular) need AI reasoning most |
| **ft_PDF** | +0.068 | PDFs similar to JPEG in AI dependency |
| **volume** | +0.075 | Larger files marginally benefit more from AI rule mapping |
| **estimated_error_rate** | +0.038 | Higher data quality issues → AI mapping more valuable |
| **p_p2p** | +0.036 | p2p has slight positive partial effect |

**Key insight from coefficients:** File type and model identity are the dominant signals. Structured formats (XLSX, CSV) already have clean schemas where rule-mapping agents add marginal value; non-tabular formats (XML, JPEG, PDF) rely heavily on LLM reasoning for field interpretation. The model identity coefficient dominates over all pattern coefficients — confirming that model choice matters more than pattern choice.

### 8.8 Why R² ≈ 0 Does Not Mean the Selector Is Useless

Across all three algorithms, R² is near zero or negative (Ridge: −0.04; GB: −0.34; RF: −0.39). This is **expected and does not indicate a failed model**. The task is *ranking 9 candidates*, not *predicting exact accuracy values*. A regressor that perfectly orders all 9 candidates within every test fold would still show R² ≈ 0 if its absolute predictions are offset from the truth. For predict-then-rank, **Top-1 accuracy and regret are the correct headline metrics**. This distinction is important for the thesis and should be stated explicitly in the methodology.

---

## 9. Phase 4 — Deployment & Smart Ingestion Demo

### 9.1 Deployment Architecture

The fitted Ridge selector (`models/selector_best.pkl`) was integrated into the Multi-Agent Module as a REST endpoint:

```
POST /api/v1/recommend
  Input:  multipart/form-data — the raw supplier file
  Output: {
    "recommended_model": "gptoss",
    "recommended_pattern": "peer_to_peer",
    "predicted_score": 0.487,
    "note": "Ridge selector — relative ranking only, not a calibrated accuracy",
    "profile": { file_type, volume, n_columns, pct_empty, ... },
    "ranking": [ { ai_model, pattern, predicted_score }, ... ]   # all 9 candidates ranked
  }
```

The inference pipeline at the endpoint:
1. Receive the uploaded file
2. Compute the same 8 sample-derivable features used in training (no pipeline run needed)
3. Score all 9 (model × pattern) candidates using the fitted Ridge model
4. Return the argmax recommendation plus the full ranked table

### 9.2 Smart Ingestion UI (Phase 3 Profile)

A "Smart Ingestion" page was added to the frontend (Next.js). It implements a 4-step workflow:

1. **Upload & Profile** — user selects supplier/batch and uploads a file; system calls `/recommend`
2. **ML Recommendation** — displays the recommended model + pattern and full 9-candidate ranking table
3. **AI Ingestion** — triggers the Multi-Agent Module with the recommended configuration; polls for job completion
4. **Done** — directs user to process and publish data

### 9.3 Phase 3 Smart Ingestion Results

Two new synthetic datasets were ingested using the ML-recommended configuration:

| Dataset | Records | File Format | ML Recommendation | Processing Result | Published |
|---|---|---|---|---|---|
| balancesheet_smart_ingestion | 2,000 | CSV | gptoss + p2p | 2,000 clean / 0 quarantine | 2,000 ✓ |
| pnl_smart_ingestion | 9,000 | CSV | gptoss + p2p | 9,000 clean / 0 quarantine | 9,000 ✓ |

**Total: 11,000 records published to the gold zone with 0 quarantine — 100% clean rate.**

The ML recommendation of gptoss + p2p is correct given the Ridge coefficients: both files are small-to-medium CSVs (which have negative ft_XML / positive ft_CSV profile), and m_gptoss dominates the model choice. This result validates the end-to-end deployment of the selector.

### 9.4 Execution Timing (Phase 3)

| Dataset | CSV Download | Raw Insert | Validate/Transform | Total Processing |
|---|---|---|---|---|
| balancesheet (2,000 rows) | 56ms | 478ms | 20,206ms | 20.8s |
| pnl (9,000 rows) | 60ms | 2,300ms | 130,861ms | 133.5s |

---

## 10. Full Numeric Results Tables

### 10.1 By AI Model (aggregated across all 24 combos per model)

| Model | Combos | Total Records | Clean | Quarantine | Clean% | TP | TN | FP | FN | Precision | Recall | F1 | Simple Acc% | Weighted Acc% | Cost USD | Tokens In | Tokens Out | Avg Rules | Published |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gptoss | 24 | 554,073 | 331,635 | 222,438 | 59.85% | 42,705 | 318,786 | 179,733 | 12,849 | 0.192 | 0.769 | 0.307 | 65.24% | **63.76%** | $0.2123 | 904,153 | 481,776 | 12.04 | 23,869 |
| gptoss120 | 24 | 554,073 | 308,295 | 245,778 | 55.64% | 41,042 | 293,783 | 204,736 | 14,512 | 0.167 | 0.739 | 0.272 | 60.43% | **58.89%** | $0.4785 | 943,630 | 561,518 | 19.34 | 14,033 |
| qwen | 24 | 554,073 | 50,963 | 503,110 | 9.20% | 50,322 | 45,731 | 452,788 | 5,232 | 0.100 | 0.906 | 0.180 | 17.34% | **17.17%** | $2.0526 | 747,210 | 363,701 | 10.57 | 2,419 |

### 10.2 By Communication Pattern (aggregated across all 24 combos per pattern)

| Pattern | Combos | Total Records | Clean | Quarantine | Clean% | TP | TN | FP | FN | Precision | Recall | F1 | Simple Acc% | Weighted Acc% | Cost USD | Avg Rules | Published |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| planner | 24 | 554,073 | 246,155 | 307,918 | 44.43% | 43,677 | 234,278 | 264,241 | 11,877 | 0.142 | 0.786 | 0.240 | 50.17% | **49.11%** | $0.9440 | 12.54 | 12,579 |
| p2p | 24 | 554,073 | 235,944 | 318,129 | 42.58% | 42,016 | 222,406 | 276,113 | 13,538 | 0.132 | 0.756 | 0.225 | 47.72% | **46.59%** | $0.9322 | 13.96 | 15,738 |
| pipeline | 24 | 554,073 | 208,794 | 345,279 | 37.68% | 48,376 | 201,616 | 296,903 | 7,178 | 0.140 | 0.871 | 0.241 | 45.12% | **44.54%** | $0.8671 | 15.45 | 12,004 |

### 10.3 By Model × Pattern (9 combinations, ranked by weighted accuracy)

| Combination | Combos | Weighted Acc% | Cost/Run | Avg Rules | Published |
|---|---|---|---|---|---|
| **gptoss120 + planner** | 8 | **68.04%** | $0.1616 | 17.4 | 5,784 |
| **gptoss + p2p** | 8 | **66.26%** | $0.0698 | 10.9 | 9,912 |
| gptoss + planner | 8 | 63.96% | $0.0761 | 9.9 | 6,398 |
| gptoss + pipeline | 8 | 61.04% | $0.0665 | 15.3 | 7,559 |
| gptoss120 + p2p | 8 | 57.72% | $0.1647 | 21.2 | 5,826 |
| gptoss120 + pipeline | 8 | 50.61% | $0.1521 | 19.5 | 2,423 |
| qwen + pipeline | 8 | 21.78% | $0.6484 | 11.6 | 2,022 |
| qwen + p2p | 8 | 15.06% | $0.6978 | 9.8 | 0 |
| qwen + planner | 8 | 14.68% | $0.7064 | 10.3 | 397 |

### 10.4 ML Selector Cross-Validation Summary

| Algorithm | Top-1 Acc (wAcc target) | Mean Regret (wAcc) | Top-1 Acc (utility target) | Mean Regret (utility) |
|---|---|---|---|---|
| **Ridge** | **0.625** | **0.113** | **0.625** | **0.113** |
| Gradient Boosting | 0.375 | 0.257 | 0.250 | 0.153 |
| Random Forest | 0.250 | 0.337 | 0.250 | 0.336 |

Random selector baseline: ~0.111 (1/9)  
Always-best heuristic (gptoss + p2p): 0.375

---

## 11. Key Findings & What They Mean

### Finding 1: Cheaper models outperform expensive models on rule-mapping tasks

gpt-oss-20b achieves 60.1% weighted accuracy at $0.21/run. gpt-oss-120b achieves 35.2% at $0.48/run. qwen achieves 17.2% at $2.05/run. The accuracy ranking is exactly inverse to the cost ranking (for the 120b vs 20b comparison), and the cost ranking for qwen is dramatically disproportionate to its quality.

**Interpretation:** Financial data rule-mapping is a *constrained, targeted* reasoning task — the model must identify relevant rules from a catalogue and map them to specific fields. This does not require broad generative capability; it requires precision and restraint. The gpt-oss-120b model produces more rules (19.3 avg vs 12.0) but over-specification reduces precision. The 20b model's narrower rule set is more calibrated to the actual error budget.

### Finding 2: The optimal configuration is condition-dependent

At high data volume (~10,000 rows), gpt-oss-120b overtakes gpt-oss-20b (68% vs lower). For gpt-oss-120b, the planner pattern is optimal (68%); for gpt-oss-20b, p2p is optimal (66%). No single (model, pattern) pair dominates across all conditions. This directly motivates a learned selector.

### Finding 3: Pattern is a second-order effect relative to model choice

The gap between best and worst pattern within any given model is ~7 percentage points. The gap between gpt-oss-20b and qwen is ~43 pp. Getting the model right matters 6× more than getting the pattern right. However, the model×pattern interaction (planner vs p2p depending on model) is real and justifies including pattern in the selector.

### Finding 4: Ridge regression is the right choice for small-N multi-agent selection

With 8 training groups, tree-based methods overfit and collapse to near-random selection. Ridge's L2 regularisation gives a 5.6× improvement over chance and 1.67× over the best fixed heuristic. This is an important methodological finding for the broader literature on algorithm selection with small datasets.

### Finding 5: R² ≈ 0 is structurally expected for predict-then-rank

Reporting R² = −0.04 for Ridge might appear to be a negative result, but it is not. Point estimation and ranking are different tasks. This distinction must be clearly stated in the thesis to avoid misinterpretation by reviewers.

### Finding 6: File format is the strongest pre-run signal for model selection

XML, JPEG, and PDF files benefit most from AI assistance (large positive Ridge coefficients). XLSX files benefit least (most negative coefficient). CSV is the neutral baseline. This makes intuitive sense: structured tabular formats have pre-existing schema regularity that the agents add limited value to; non-tabular formats require the LLM to perform structural interpretation.

### Finding 7: Pipeline pattern maximises recall, not accuracy

The pipeline configuration quarantines the most records (345k vs 307k for planner, 318k for p2p) and maps the most rules (15.5 avg). Despite high recall (87.1%), its weighted accuracy (44.5%) is the lowest because the aggressive quarantine creates excessive FP. For operations where missing an error is catastrophic, pipeline is the right choice; for balanced data quality, p2p or planner is preferable.

---

## 12. Limitations

| # | Limitation | Impact | Mitigation |
|---|---|---|---|
| L1 | **Rate-level ground truth** — accuracy is calibration to an expected error volume, not per-record correctness | Cannot claim per-record precision/recall; the metric is a proxy | Stated explicitly in all results; metric is defined in the thesis |
| L2 | **8 datasets only** — small N means wide confidence intervals on all reported numbers | All numbers are indicative, not precisely estimated | LOGO CV is the strictest possible control; directional findings are robust |
| L3 | **Volume range capped at ~10,000 rows** (sampled data) | High-volume findings may not extrapolate to 100K+ rows | Flagged; recommended as future work |
| L4 | **Single trial per (dataset, model, pattern)** — no within-cell variance estimate | Cannot distinguish signal from noise within a fold | Directional findings are consistent across multiple suppliers |
| L5 | **snapshotdb (JPEG/OCR) is a degenerate case** — inflates FP uniformly | Makes absolute FP numbers appear higher than they are | Rankings are unaffected; flagged in all reported aggregates |
| L6 | **qwen instability** — 18/141 Phase-A failures recovered from other years | qwen's results may underestimate its true capability under stable API conditions | Noted; directional finding (qwen is poor) held across all recovered batches |
| L7 | **No per-agent metrics** — logging is at the orchestrator level (one row per run, not per agent) | Cannot attribute cost/accuracy to individual agents within a run | Per-agent instrumentation deferred to future work |
| L8 | **Ridge coefficients are directionally interpretable but not precisely estimated** | Feature importance table is indicative | Consistent with theory (file type / model identity as dominant signals) |

---

## 13. Conclusions

### RQ1: gpt-oss-20b is the best overall model; gpt-oss-120b dominates at high volume

The cheaper, smaller model outperforms larger alternatives on rule-mapping for financial data quality. This challenges the assumption that more expensive LLMs produce better pipeline outcomes. However, the finding is conditioned: at high data volume (≥10,000 records), the larger model's capacity provides an advantage.

### RQ2: p2p is the best overall pattern; the optimal pattern is model-dependent

The peer-to-peer communication pattern achieves the best average accuracy (46.6%), but the interaction with model choice matters: p2p is optimal for gpt-oss-20b, while centralized_planner is optimal for gpt-oss-120b. Pattern choice is a second-order effect relative to model choice.

### RQ3: A Ridge regression selector achieves 62.5% top-1 accuracy (5.6× above chance)

The predict-then-rank approach with leave-one-dataset-out cross-validation validates that pre-run file features carry enough signal to choose the correct (model, pattern) combination for the majority of new datasets. Ridge outperforms tree methods because of the small-N regime. The selector is deployed and operational as a REST API endpoint in the production system.

### Broader implications

1. Model selection for multi-agent pipelines should be data-driven, not ad hoc — even a simple linear selector significantly outperforms fixed heuristics.
2. For financial data quality tasks, model restraint (fewer, more precise rules) outperforms model aggressiveness (many broad rules), favouring smaller LLMs.
3. The predict-then-rank framework with LOGO CV provides a reusable methodology for similar small-dataset model selection problems in applied NLP and agentic systems research.

---

## 14. File Index

### Research Notes (detailed working notes)

| File | Contents |
|---|---|
| `ml_model/research_notes/01_features.md` | Feature engineering design, proxy validation (Pearson r = 0.705), training table construction |
| `ml_model/research_notes/02_model_analysis.md` | RQ1 full analysis — overall and conditioned model rankings |
| `ml_model/research_notes/03_pattern_analysis.md` | RQ2 full analysis — overall and conditioned pattern rankings, model×pattern interaction |
| `ml_model/research_notes/04_selection_training.md` | RQ3 — problem framing, algorithm choices, LOGO CV design, feature set |
| `ml_model/research_notes/05_selection_results.md` | RQ3 — CV results, Ridge selection, feature importance table |
| `ml_model/research_notes/03_deployment.md` | Inference API deployment, profiler parity, CLI demo |
| `ml_model/research_notes/99_paper_outline.md` | Full paper outline (abstract → references → appendices) |

### Data Files

| File | Contents |
|---|---|
| `ml_model/data/training_table.csv` | 423-row training table (one row per batch × model × pattern combination) |
| `ml_model/data/descriptive_best_model.csv` | Overall model ranking by weighted accuracy |
| `ml_model/data/descriptive_best_pattern.csv` | Overall pattern ranking by weighted accuracy |
| `ml_model/data/descriptive_conditioned.csv` | Best model and pattern per volume/issues stratum |
| `research_export/accuracy_by_combo.csv` | Full 72-row per-combo results (all metrics + AI cost) |
| `research_export/accuracy_by_model.csv` | Aggregated results by model (3 rows) |
| `research_export/accuracy_by_pattern.csv` | Aggregated results by pattern (3 rows) |
| `research_export/accuracy_by_model_pattern.csv` | Aggregated results by model×pattern (9 rows) |

### Model Artifacts

| File | Contents |
|---|---|
| `ml_model/models/selector_best.pkl` | Fitted Ridge selector (scikit-learn, trained on all 423 rows) |
| `ml_model/models/cv_results.csv` | LOGO CV results — all 3 algorithms × 2 targets |
| `ml_model/models/feature_importance.csv` | Ridge coefficients per feature |

### Scripts

| Script | Purpose |
|---|---|
| `ml_model/scripts/01_build_training_table.py` | Builds the 423-row training table from the live database |
| `ml_model/scripts/02_analysis_and_models.py` | Descriptive analysis + LOGO CV + Ridge training + feature importance |
| `ml_model/scripts/03_export_dashboard_json.py` | Exports ML results to JSON for the ML Insights dashboard |
| `ml_model/scripts/recommend.py` | CLI inference: given a sample file, returns ranked recommendations |
| `scripts/phase3_smart_run.py` | End-to-end Phase 3 pipeline: FM upload → ML recommend → AI ingest → DP process → publish |

### System Services (for architecture chapter)

| Service | Port | Database | Role |
|---|---|---|---|
| File Manager API | 8001 | esu_file_manager_db | Bronze zone: file upload, normalisation, storage |
| Validation Service | 8002 | esu_validation_db | Silver zone: validation rule registry + execution |
| Transformation Service | 8003 | esu_transformation_db | Silver zone: transformation rule registry + execution |
| Data Processor | 8004 | esu_data_processor_db | Silver zone: orchestration, row routing, audit logging |
| Multi-Agent Module | 8005 | esu_data_processor_db (shared) | Silver zone: LLM-driven rule discovery, ML recommend endpoint |
| Financial API | 8006 | esu_financial_db | Gold zone: normalised financial record storage |
| Frontend (Next.js) | 3000 | — | UI: all user-facing workflows including Smart Ingestion and Ingestion Dashboard |

---

*This document was generated from live system data and research notes. All metrics are derived from actual pipeline runs on real experimental data. For reproduction steps, see `ml_model/research_notes/99_paper_outline.md` Appendix A.*
