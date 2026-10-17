# ML Implementation Plan — AI-Model & Communication-Pattern Selection

**Goal:** Learn, from the Phase-2 experiment results, (a) which AI model and (b) which communication
pattern perform best overall and under specific conditions (large volume, many data issues), and
(c) build a **selection model** that, given a *new* supplier's sample file, recommends the AI model
and communication pattern to use — eventually per agent.

This document is the master plan. Each phase produces a dated research note in `research_notes/`
capturing rationale and decisions, to be lifted directly into the research paper.

---

## 0. Research questions → deliverables

| # | Your ask | Framing | Deliverable |
|---|---|---|---|
| Q1 | Best **AI model** — overall, large volume, many issues, per agent | Regression + conditioned (stratified) analysis + feature importance | `notes/02_model_analysis.md`, charts |
| Q2 | Best **communication pattern** — overall, large volume, many issues | Same as Q1, pattern as the factor | `notes/03_pattern_analysis.md` |
| Q3 | **Selection model** — pick model + pattern for a new sample file | *Predict-then-rank* (regressor scores every candidate → argmax) + 3 algorithms compared | trained model + `notes/05_selection_model.md` |
| Q4 (implied) | Per-agent model selection | Needs new instrumentation + mixed-model experiments (see Phase 5) | design + pilot |
| Q5 (you raised) | Capture & show time / cost / tokens per round | Dashboard + logging already in `ai_execution_log`; surface it | Phase 0 |

---

## 1. Data assets & honest gaps

**Have now (from the completed Phase-2 run):**
- **72 combo rows** (`research_export/accuracy_by_combo.csv`) — accuracy/TP/TN/FP/FN + AI cost/tokens/rules per (dataset × model × pattern).
- **423 per-batch rows** (supplier-stats `batches[]`) — per (dataset × year × model × pattern) with real volume (453–10,000) and clean/quarantine. **This is our primary training granularity** (more rows, real volume variance).
- **405 AI-log rows** (`ai_execution_log`) — tokens, cost, duration, rules_mapped, rules_created, field_mappings per run.
- **8 ground-truth rows** — expected error rate, file format, error types, ambiguity per base dataset.

**Gaps (must be stated in the paper):**
1. **No per-agent metrics.** `ai_execution_log.agent_name` only holds orchestrator-level rows — every agent in a run used the *same* model. ⇒ "best model per agent" is **not answerable from current data**; it requires Phase 5 (instrumentation + mixed-model runs).
2. **Limited volume range.** Sampled data is 453–10,000 rows/batch; the "large volume" question is weakly powered. ⇒ recommend a targeted large-volume run (Phase 0b) using a subset of `raw_data/generated` (250K–1M rows).
3. **Small dataset count (8).** Only 8 base datasets ⇒ grouped cross-validation by dataset gives 8 folds. Small — favour simple, regularised models and report variance honestly.
4. **Single trial per combo** — no repeat-run variance. Optional Phase 5b: repeat a few combos ×3 for a noise estimate.

---

## 2. Phase 0 — Instrumentation & dashboard (unblocks everything, fixes your reported gap)

**0a. Surface time / cost / tokens per round (you don't see these on the dashboard).**
- Add DP endpoint `GET /api/v1/dashboard/ai-metrics` aggregating `ai_execution_log` by combo / model / pattern (sum tokens, sum cost, avg duration, counts).
- Add BFF route `/api/bff/dashboard/ai-metrics`.
- Add a **"Cost & Timing" dashboard section**: cards (total cost, total tokens, avg round time) + charts (cost by model, tokens by pattern, duration distribution) + a per-combo table.
- *Rationale note:* data already exists in `ai_execution_log`; this is a surfacing task, and it also makes the ML cost/time features auditable.

**0b. (Optional, recommended) Per-agent + larger-volume capture** — prerequisite for Q4 and a stronger Q1/Q2:
- Change orchestrators to call `db_writer.log_ai_execution(...)` **once per agent** (agent_name = SchemaAgent/RuleDiscovery/RuleMapper/RuleWriter/FieldMapping) with that agent's own tokens/cost/duration.
- Run a targeted large-volume pass (e.g. 1 batch/supplier from `generated`, 3 models × 3 patterns) to extend volume range.

---

## 3. Phase 1 — Dataset construction & feature engineering

Build `ml_model/data/training_table.csv`, one row per **(dataset × year × model × pattern)** (~423 rows).

### 3.1 Feature hygiene — the critical design rule
Selection features must be **computable from a raw sample file BEFORE any AI runs** — otherwise it's leakage (you can't use rules_mapped to decide which model to run; that's an output of running it).

**Input features (X) — known pre-selection, from the sample file + a light profiler:**
| Feature | Type | Source |
|---|---|---|
| `file_type` | categorical (CSV/XML/XLSX/PDF/JPG) | file extension |
| `volume` (record count) | numeric (log-scaled) | sample/file |
| `n_columns` | numeric | sample header |
| `pct_empty_cells` | numeric | sample profiler |
| `pct_type_inconsistent` | numeric (values not matching inferred column type) | sample profiler |
| `pct_nonascii_or_ocr_noise` | numeric | sample profiler |
| `header_cleanliness` | numeric (fraction of headers that are clean identifiers) | sample profiler |
| `estimated_error_rate` | numeric (proxy from the above) | profiler |

> The ground-truth `expected_error_rate_pct` is a **label/analysis variable only** — NOT a deployment feature (unknown for new files). We will validate that our sample-derived `estimated_error_rate` correlates with it (`notes/01_features.md`).

**Decision variables (the thing the selector chooses):** `ai_model` ∈ {gptoss-20b, gptoss-120b, qwen}, `pattern` ∈ {pipeline, planner, p2p}.

**Target (y):** configurable **utility** (see §3.2).

**Audit-only columns (not used as X — would leak):** rules_mapped, field_mappings, clean/quarantine counts, actual accuracy, cost, tokens, duration. These are *outcomes* used to build y and for Q1/Q2 analysis.

### 3.2 Target definition (DECISION NEEDED — see §9)
Primary target = **weighted accuracy** (data-quality calibration). We also define a **cost-aware utility** so the selector can trade accuracy against money/latency:

```
utility = w_acc · norm(weighted_accuracy)
        − w_cost · norm(ai_cost_usd)
        − w_time · norm(ai_duration_ms)
```
Default weights `w_acc=1.0, w_cost=0.2, w_time=0.1` (accuracy-dominant). Report results for pure-accuracy and cost-aware targets side by side.

---

## 4. Phase 2 — Descriptive analysis (answers Q1 & Q2)

For "overall / large volume / many issues", compute conditioned performance:
- **Overall:** micro-averaged weighted accuracy per model and per pattern (already in `research_export/accuracy_by_model*.csv`).
- **Large volume:** stratify rows by `volume` tertiles (low/med/high); report best model & pattern per stratum.
- **Many issues:** stratify by `expected_error_rate` (or `estimated_error_rate`) tertiles; report best model & pattern per stratum.
- **Interaction:** a regression `weighted_accuracy ~ model * pattern * volume_bucket * issue_bucket` + **feature-importance / partial-dependence** to quantify *when* each wins.
- Output: ranked tables + heatmaps (`notes/02`, `notes/03`).

---

## 5. Phase 3 — Selection model (answers Q3)

### 5.1 Approach — Predict-then-rank (recommended over direct classification)
- Train a **regressor** `score = f(file_features, model, pattern)`.
- At inference for a new file: enumerate all 9 (model × pattern) candidates, predict score for each, **pick argmax**. (Per agent later: same idea per agent.)
- *Why not a direct 9-class classifier?* Only 8 datasets ⇒ 8 labels — far too few to classify 9 classes. Predict-then-rank reuses all 423 rows and naturally supports the cost-aware utility and "top-k" recommendations. We will still report a **direct classifier baseline** for completeness.

### 5.2 Three candidate ML algorithms (compare, pick best by accuracy)
1. **Decision Tree / Ridge Regression** — interpretable baseline.
2. **Random Forest Regressor** — robust, handles interactions, gives feature importance.
3. **Gradient Boosting Regressor** (XGBoost or sklearn GBR) — usually strongest on tabular.

### 5.3 Validation — leave-one-dataset-out (grouped) CV
Group by **base supplier** so years of the same supplier never span train/test (prevents leakage). 8 folds.

### 5.4 Evaluation metrics
- **Predictor quality:** MAE / R² of score prediction (grouped CV).
- **Selection quality (the headline):**
  - **Top-1 selection accuracy** — did argmax pick the true-best combo for the held-out dataset?
  - **Top-3 hit rate**.
  - **Regret** — accuracy (or utility) lost vs the oracle best combo.
  - **Spearman ρ** — predicted vs actual candidate ranking.
- Pick the ML algorithm with best Top-1 accuracy / lowest regret (as you requested: choose one model by accuracy).

---

## 6. Phase 4 — Deployment / inference artifact
- `ml_model/scripts/recommend.py <sample_file>`: profiles the sample → builds features → scores 9 candidates → prints recommended (model, pattern) + predicted accuracy/cost/time and the ranked table.
- Persist the chosen fitted model (`ml_model/models/selector.pkl`) + the feature profiler.
- (Optional) expose as an MAM endpoint `POST /recommend` for the UI "AI-powered ingestion" flow.

---

## 7. Phase 5 — Per-agent selection (Q4, needs new data)
1. Phase 0b instrumentation (per-agent logging).
2. **Mixed-model experiment:** run combos where each agent is independently assigned a model (design: fractional factorial to keep runs bounded), logging per-agent outcome contribution.
3. Re-fit the selector **per agent** (same predict-then-rank), producing a per-agent model recommendation.
- *Note:* this is a research extension; scoped separately because it needs fresh runs.

---

## 8. Documentation strategy (for the research paper)
Each phase writes `ml_model/research_notes/NN_<topic>.md` containing: **objective, method, decisions + rationale, results, limitations**. Index in `research_notes/README.md`. These are written to be paste-ready for the paper's Methodology and Results sections. A final `notes/99_paper_outline.md` stitches them into paper sections.

---

## 9. Decisions I need before Phase 1 (defaults in **bold**)
1. **Target:** pure weighted-accuracy, OR cost-aware utility, OR **both (report both; select on accuracy)**.
2. **Per-agent (Q4):** **defer to Phase 5** (needs new runs) vs do now (adds instrumentation + a run cycle).
3. **Large-volume data (Phase 0b):** **run a small `generated` large-volume pass** to strengthen the volume analysis, vs proceed with sampled only and caveat it.
4. **Tooling:** **scikit-learn** (lightweight, host Python) vs add XGBoost/LightGBM.

---

## 10. Risks & limitations (paper-ready)
- Small sample (8 datasets) → wide CV variance; emphasise interpretable models + report CIs.
- Rate-level (not record-level) ground truth → accuracy is calibration, not classification.
- Single trial per combo → no noise estimate (optional repeats).
- snapshotdb degenerate (OCR) → exclude or flag in all analyses.
- Deployment features are sample-derived proxies → validate proxy↔ground-truth correlation.

---

## Phase checklist
- [x] P0a Dashboard cost/time/token surfacing — DP endpoint + BFF + AiMetricsPanel in Timing tab (2026-10-16)
- [ ] P0b (opt) per-agent logging + large-volume run — **DEFERRED to Phase 5** (needs new instrumentation + runs)
- [x] P1 Feature profiler + training table + `notes/01` — 423-row training_table.csv, proxy r=0.705 (2026-10-16)
- [x] P2 Descriptive model/pattern analysis + `notes/02`,`notes/03` — conditioned best model/pattern by volume & issues strata (2026-10-16)
- [x] P3 Train 3 selectors, grouped CV, pick best + `notes/04`,`notes/05` — Ridge wins top-1=0.625, regret=0.113 (2026-10-16)
- [x] P4 `recommend.py` inference artifact + `POST /api/v1/recommend` MAM endpoint + AI Ingestion UI integration (2026-10-16)
- [ ] P5 (opt) per-agent extension — **DEFERRED** (needs per-agent logging + mixed-model experiment runs)
- [x] P9 paper outline stitch — `notes/99_paper_outline.md` (abstract → intro → methods → results → discussion → limitations) (2026-10-16)
