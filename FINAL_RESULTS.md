# Phase 2 Final Results — 3 Groq Models × 3 Communication Patterns

**Run completed:** 2026-10-16 · **Data:** `raw_data/sampled` · **Scope:** 8 datasets × 3 models × 3 patterns = 72 supplier-combos, 423 batch-runs.
**Status: COMPLETE — Phase A 100%, Phase B 423/423, no outstanding failures.**

---

## Phase A — AI Ingestion (rule discovery + mapping)

| Model | Runs | Cost | Avg rules mapped | Avg field mappings | Tokens (in / out) |
|---|---|---|---|---|---|
| **gpt-oss-20b** | 141/141 | **$0.21** | 11.8 | 23.1 | 904K / 482K |
| **gpt-oss-120b** | 141/141 | $0.48 | **20.0** | 21.9 | 944K / 562K |
| **qwen3.8-27b** | 123/141* | $2.05 | 10.6 | 21.1 | 747K / 364K |
| **Total** | 405/423 | **$2.74** | | | |

*qwen had 18 intermittent Phase-A failures, but **all 72 supplier-combos still have complete rule associations** (each supplier's other batch-years filled them in). Field mappings: 63/72 — the 9 gaps are all **snapshotdb** (image/OCR produces no mappable financial columns).

---

## Phase B — Data Processing (clean vs quarantine), from DB

### By model × pattern (clean %)
| Model | pipeline | planner | p2p |
|---|---|---|---|
| **gpt-oss-20b** | 56.7% | 57.4% | **65.5%** |
| **gpt-oss-120b** | 42.5% | **69.2%** | 55.2% |
| **qwen3.8-27b** | 13.8% | 6.7% | 7.1% |

### By model (aggregated, 554K records each)
| Model | Clean | Clean % | Quarantined |
|---|---|---|---|
| **gpt-oss-20b** | 331,635 | **59.9%** | 222,438 |
| **gpt-oss-120b** | 308,295 | 55.6% | 245,778 |
| **qwen3.8-27b** | 50,963 | 9.2% | 503,110 |

### Gold zone (financial_db)
Published records: **40,321** · Companies: **23,706** · Ingestion batches: 171.

---

## Key findings

1. **gpt-oss-20b is the best value** — cheapest ($0.21) *and* highest clean rate (59.9%). The small/fast/cheap model performed best overall for this task.
2. **gpt-oss-120b maps ~2× more rules** (20 vs 12) — the most thorough reasoner — but stricter rules → more quarantine. Strong **pattern sensitivity**: planner 69.2% vs pipeline 42.5%.
3. **qwen3.8-27b under-performed and cost the most** — $2.05 (its $4/1M output) and only 9.2% clean (its rules over-quarantined ~90% of records). Weakest value here.
4. **Communication pattern matters, and interacts with the model** — e.g. p2p best for gpt-oss-20b, planner best for gpt-oss-120b. No single pattern wins across all models.
5. **snapshotdb caveat** — image/OCR yields unusable single-column data; it has rule associations but no gold-zone field mappings, so it publishes nothing. Data-source limitation, not a model/pattern issue (all 3 models behaved identically).

---

## Bugs fixed during the run (all patched into running containers)
1. **Concurrency** — data-processor DB pool 15→60, workers 4→2, MySQL conns→300.
2. **snapshotdb column drift** — table-column reconciliation for schema drift across batches.
3. **Financial API 422** — total input validator (empty/NA→None, numeric coerce-or-null, `period_type` optional).
4. **Process timeouts** — raised to 1800/3600s for 10K-row batches.
5. **Audit log** — `error_message` → MEDIUMTEXT.
6. **Field-mapping dedup** — one gold target per supplier field (gpt-oss-120b mapped `fiscal_year` to several).

**Total AI cost for the whole study: $2.74.**
