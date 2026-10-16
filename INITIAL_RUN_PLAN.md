# Initial Run Plan — 3 Groq Models × 3 Patterns (Sampled Data)

**Date prepared:** 2026-10-14
**Scope:** All 8 datasets, 3 Groq models, 3 communication patterns, `raw_data/sampled`.
**Ollama is kept in the codebase but excluded from this run** (run later with `--models ollama`).

---

## Models & patterns

| Model (label) | Groq id | In $/1M | Out $/1M |
|---|---|---:|---:|
| `gpt-oss-20b` | `openai/gpt-oss-20b` | 0.075 | 0.30 |
| `gpt-oss-120b` | `openai/gpt-oss-120b` | 0.15 | 0.60 |
| `qwen3.8-27b` | `qwen/qwen3.8-27b` | 0.80 | 4.00 |

Patterns: `pipeline`, `centralized_planner` (planner), `peer_to_peer` (p2p).

→ **9 combos** (3×3) · **72 supplier-combos** (8 suppliers × 9) · **423 runs** (47 batch-years × 9).

---

## Expectations

### ⏱️ Time — total **~4.3 hours**

| Phase | Detail | Wall-clock |
|---|---|---|
| **A — AI ingestion** | 3 model groups run in parallel (141 runs each); gpt-oss-120b is the slowest group | **~46 min** |
| **B — Data processing** | 423 runs, ~183K records/combo-pass, 4 parallel workers (quantfeed serial) | **~3.6 h** |

### 💲 Cost — total **~$2.80** (Phase B is $0, no AI)

| Model | Full-run cost |
|---|---:|
| gpt-oss-20b | ~$0.21 |
| gpt-oss-120b | ~$0.39 |
| qwen3.8-27b | ~$2.20 |

> Cost is dominated by qwen's $4/1M output price. All AI cost is in Phase A; data processing is free.

### 💾 Volume — disk growth **~2.3 GB**

| Store | Growth |
|---|---:|
| File store (original + converted CSV × 9 combos) | ~1.0 GB |
| MySQL (raw + clean/quarantine, ~1.65M records) | ~0.8 GB |
| Output CSVs (clean + quarantine) | ~0.5 GB |

---

## Commands

```bash
# 1. Clean previous run data (keeps validation/transformation rules)
python3 scripts/reset_pipeline_data.py

# 2. Full run — AI ingestion + data processing + publish
python3 scripts/phase2_run.py --phase all --test --models gptoss,gptoss120,qwen
```

`--test` → uses `raw_data/sampled`. `--models gptoss,gptoss120,qwen` → the 3 Groq models only.

### Later: add Ollama for more visibility (no reset)
```bash
python3 scripts/phase2_run.py --phase all --test --models ollama
```
> Ollama is slow (~226s/run, local): Phase A ~8.9 h. Run it overnight.

---

## Notes / caveats
- Record counts are measured for CSV; XML/XLSX/PDF/JPG (asialink, premium, emerging, alpha, snapshot) are estimates — volume/time may vary ±30%.
- AI sees **schema only** (column names + types from a 5-row sample), never raw data — so AI cost/time is independent of row counts.
- Container reminder: if `esu_multi_agent` is recreated via `docker-compose up`, re-copy source files and `pip install pymysql pandas` (Docker Hub rebuild still pending).
