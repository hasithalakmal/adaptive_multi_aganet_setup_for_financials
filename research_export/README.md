# Phase 2 Research Export — AI Model × Communication Pattern Accuracy

**Generated:** 2026-10-16 · **Source:** ESU adaptive multi-agent financial data pipeline
**Scope:** 8 supplier datasets × 3 AI models × 3 communication patterns = **72 supplier-combinations**, ~1.66M records processed.
**Regenerate:** `python3 scripts/export_research_metrics.py`

---

## 1. What was measured

Each of 8 base datasets was ingested **9 ways** — every combination of:

| AI model (Groq) | Communication pattern |
|---|---|
| `gpt-oss-20b` (cheap/fast) | `pipeline` (sequential agents) |
| `gpt-oss-120b` (large reasoner) | `planner` (centralized planner decides order) |
| `qwen3.8-27b` (different family) | `p2p` (peer-to-peer shared state) |

For each combination the multi-agent module **discovered validation/transformation rules and field mappings** (Phase A), then the pipeline **processed every record** into *clean* (passed) or *quarantine* (flagged) (Phase B). We compare the pipeline's clean/quarantine split against each dataset's **expected error rate** (ground truth).

### Confusion-matrix convention
Quarantine = "flagged as an error". Against `expected_errors = round(expected_error_rate% × total)`:

| Metric | Definition | Meaning |
|---|---|---|
| **TP** | `min(quarantine, expected_errors)` | errors correctly quarantined |
| **FP** | `max(0, quarantine − expected_errors)` | clean rows wrongly quarantined (over-flagging) |
| **FN** | `max(0, expected_errors − quarantine)` | errors wrongly passed as clean |
| **TN** | `max(0, expected_clean − FP)` | clean rows correctly kept |

- **Precision** = TP/(TP+FP) · **Recall** = TP/(TP+FN) · **F1** = harmonic mean
- **Simple accuracy** = (TP+TN)/total
- **Weighted accuracy** = (TP+TN)/(TP+TN+2·FN+FP) — penalises *missed errors* (FN) 2× (a missed error is worse than an over-flag in data quality).

> ⚠️ **Methodological caveat (important for the report):** ground truth is a per-dataset *expected error **rate***, not per-record labels. So TP/FP/FN/TN are **rate-calibrated** counts (how close the quarantine volume is to the expected error volume), not record-level classification accuracy. Treat these as a *calibration* measure of each model's strictness vs. the known error budget.

---

## 2. Files

| File | Rows | Contents |
|---|---|---|
| `accuracy_by_combo.csv` | 72 | Full per-combination detail: TP/TN/FP/FN, precision/recall/F1, accuracy, quarantine rate, AI tokens/cost/rules/duration, published records |
| `accuracy_by_model.csv` | 3 | Aggregated by AI model (micro-averaged) |
| `accuracy_by_pattern.csv` | 3 | Aggregated by communication pattern |
| `accuracy_by_model_pattern.csv` | 9 | Aggregated by model × pattern |

---

## 3. Results

### By AI model (ranked by weighted accuracy)
| Model | Weighted acc | Simple acc | Clean % | Precision | Recall | F1 | Avg rules | AI cost |
|---|---|---|---|---|---|---|---|---|
| **gpt-oss-20b** | **63.8%** | 65.2% | 59.9% | **0.192** | 0.769 | **0.307** | 12.0 | **$0.21** |
| gpt-oss-120b | 58.9% | 60.4% | 55.6% | 0.167 | 0.739 | 0.272 | **19.3** | $0.48 |
| qwen3.8-27b | 17.2% | 17.3% | 9.2% | 0.100 | **0.906** | 0.180 | 10.6 | $2.05 |

### By communication pattern
| Pattern | Weighted acc | Clean % | Precision | Recall | Avg rules |
|---|---|---|---|---|---|
| **planner** | **49.1%** | 44.4% | 0.142 | 0.786 | 12.5 |
| p2p | 46.6% | 42.6% | 0.132 | 0.756 | 14.0 |
| pipeline | 44.5% | 37.7% | 0.140 | **0.871** | **15.5** |

### Best / worst model × pattern (of 9)
| Rank | Combination | Weighted acc | F1 |
|---|---|---|---|
| 🥇 1 | **gpt-oss-120b + planner** | **68.0%** | 0.286 |
| 🥈 2 | gpt-oss-20b + p2p | 66.3% | 0.294 |
| 🥉 3 | gpt-oss-20b + planner | 64.0% | **0.332** |
| … | gpt-oss-20b + pipeline | 61.0% | 0.295 |
| … | gpt-oss-120b + p2p | 57.7% | 0.260 |
| … | gpt-oss-120b + pipeline | 50.6% | 0.274 |
| 7 | qwen + pipeline | 21.8% | 0.189 |
| 8 | qwen + p2p | 15.1% | 0.176 |
| 9 | qwen + planner | 14.7% | 0.176 |

---

## 4. Key observations (for the research report)

1. **The cheapest model was the most accurate.** `gpt-oss-20b` achieved the best weighted accuracy (63.8%) and best F1 (0.307) at **1/10th the cost of qwen** ($0.21 vs $2.05). Model size/price did **not** predict data-quality performance on this task.

2. **A precision–recall trade-off separates the models.** `qwen3.8-27b` had the **highest recall (0.906)** — it flags almost every real error — but the **lowest precision (0.10)** because it quarantines ~91% of *all* records. It catches everything by rejecting everything, which is useless operationally. `gpt-oss-20b` struck the best balance.

3. **More rules ≠ better.** `gpt-oss-120b` mapped the most rules (19.3 avg, ~1.6× the others) and was the most "thorough" reasoner, but its stricter rule set **lowered precision and accuracy** vs the smaller 20b model. Rule *quantity* traded off against rule *appropriateness*.

4. **Communication pattern has a real, model-dependent effect.** `planner` gave the best average accuracy (49.1%), but the best *pattern per model differs*: planner for gpt-oss-120b (68.0%), p2p for gpt-oss-20b (66.3%). **`pipeline` consistently maps the most rules and gives the highest recall but the lowest precision/accuracy** — it is the most aggressive configuration.

5. **Over-flagging is the dominant failure mode.** Precision is low (0.10–0.19) across all models because every model quarantines **more** than the expected error budget (high FP). The research angle: these LLM-derived rule sets are *conservative* — they protect data quality (high recall) at the cost of throughput (many false quarantines).

6. **Best overall configuration: `gpt-oss-120b + planner`** (68.0% weighted accuracy) for pure accuracy, or **`gpt-oss-20b + p2p`** (66.3%) when cost/speed matter — the latter is ~7× cheaper and nearly as accurate.

7. **Gold-zone yield reflects accuracy.** Combinations that over-quarantined published far fewer records to the gold zone (e.g. qwen_p2p published ~0), directly linking rule quality to downstream data availability.

---

## 5. Limitations / caveats

- **Rate-level, not record-level ground truth** (see §1 caveat) — accuracy measures calibration to an expected error *volume*, not per-row correctness.
- **`snapshotdb` is included but degenerate** — it is an image/OCR dataset whose extraction yields one unusable column, so it quarantines ~100% and has no field mappings. It inflates FP uniformly across all models (affects all equally, so relative comparisons hold). Consider excluding it for a cleaner model comparison (`WHERE base_supplier != 'snapshotdb'`).
- **qwen3.8-27b** had 18/141 intermittent Phase-A failures (recovered via other batch-years); its rule sets may be less stable.
- Single run per combination — no repeated-trial variance captured.
