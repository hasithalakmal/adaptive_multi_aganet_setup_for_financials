# Phase 2 Execution Plan
## Multi-Model AI Comparison — 72 Supplier Combinations

**Goal:** Run all 8 financial datasets through every combination of AI model × communication pattern to compare accuracy, cost, and speed. Results feed the Ingestion Dashboard for side-by-side comparison.

---

## Naming Convention

Each supplier registration follows this pattern:

```
<base_supplier>_<model>_<pattern>
```

| Code | Represents |
|---|---|
| `claude` | Anthropic Claude Sonnet 4.6 (cloud API) |
| `groq` | Groq — llama-3.3-70b-versatile (cloud API, fast inference) |
| `ollama` | Ollama — llama3.1:8b (local Docker container, free, no API cost) |
| `pipeline` | Pipeline pattern — agents run sequentially, each output feeds next |
| `planner` | Centralized planner — LLM first decides the execution plan, then runs agents |
| `p2p` | Peer-to-peer — agents share state via an in-memory message board |

**Examples:**
- `alpha_reports_claude_pipeline` — alpha_reports dataset, Claude Sonnet, Pipeline
- `premium_fundamentals_groq_p2p` — premium_fundamentals dataset, Groq, Peer-to-Peer
- `snapshotdb_ollama_planner` — snapshotdb dataset, Ollama local, Centralized Planner

**Total:** 8 base suppliers × 3 models × 3 patterns = **72 supplier combinations**

---

## 8 Base Datasets

| Base Supplier | Format | Batches | Country | Expected Error Rate |
|---|---|---|---|---|
| `quantfeed` | CSV | 2018–2024 (7 years) | US | 3% |
| `northstar` | CSV | 2019–2024 (6 years) | US | 8% |
| `eurometrics` | CSV | 2020–2024 (5 years) | EU | 12% |
| `asialink` | XML | 2019–2024 (6 years) | AS | 15% |
| `premium_fundamentals` | XLSX | 2017–2024 (8 years) | US | 5% |
| `emerging_edge` | XLSX | 2020–2024 (5 years) | EM | 18% |
| `alpha_reports` | PDF | 2020–2024 (5 years) | US | 6% |
| `snapshotdb` | JPEG | 2020–2024 (5 years) | US | 25% |

---

## What Each AI Run Does (Per Combination)

```
1. Upload file to File Manager (Bronze Zone)
         │
         ▼
2. Run AI Ingestion (Multi-Agent Module)
   ┌─────────────────────────────────────────┐
   │  SchemaAgent       → reads CSV headers  │
   │  RuleDiscoveryAgent → identifies gaps   │
   │  RuleWriterAgent   → generates new .py  │
   │  RuleMapperAgent   → assigns rules to   │
   │                       fields            │
   │  FieldMappingAgent → maps fields to     │
   │                       Gold Zone schema  │
   └─────────────────────────────────────────┘
   Saves to DB:
   • supplier_rule_association (which rules apply)
   • supplier_rule_params (field names per rule)
   • supplier_field_mapping (supplier field → gold field)
   • ai_execution_log (tokens, cost, timing per agent)
         │
         ▼
3. Process Data (Data Processor)
   • Applies transformation + validation rules row by row
   • Routes: PASS → clean_data | FAIL → quarantine_data
         │
         ▼
4. Publish to Financial API (Gold Zone)
   • Applies field mapping + unit multipliers
   • Writes to income_statement, balance_sheet, etc.
```

---

## Execution Phases

### Phase A — AI Ingestion
- **Parallelism:** 3 model groups run simultaneously (Claude, Groq, Ollama)
- **Within each group:** serial (one batch at a time to respect API rate limits)
- **Why serial within group:** Claude and Groq have per-minute token limits; running 24 requests simultaneously would hit them
- **Ollama:** runs locally in Docker, no rate limits, still serial for stability

### Phase B — Data Processing + Publish
- **Parallelism:** up to 4 workers (configurable with `--data-workers`)
- `quantfeed` always runs serially (1M-row files, heavy DB load)
- All other combinations run in parallel

---

## Pre-Execution Checklist

### System Readiness

- [ ] All Docker services running: `docker compose ps`
- [ ] Ollama model pulled: `docker exec esu_ollama ollama list` — should show `llama3.1:8b`
- [ ] API keys set in `.env`: `CLAUDE_API_KEY` and `GROQ_API_KEY`
- [ ] Existing data cleared (see step 1 below)

### Database Field Lengths (already migrated)
- `suppliers.supplier_code` → `varchar(150)` ✓ (was 45)
- `supplier_field_mapping.supplier_code` → `varchar(150)` ✓
- `supplier_ground_truth.supplier_code` → `varchar(150)` ✓
- `ingestion_batches.supplier_code` (Financial DB) → `varchar(150)` ✓
- New table: `ai_execution_log` ✓
- New columns: `batch_execution_audit.ai_model`, `.communication_pattern` ✓
- New column: `suppliers.base_supplier_code` ✓

---

## Step-by-Step Execution

### Step 1 — Reset (wipe all previous data)

```bash
python scripts/reset_pipeline_data.py --dry-run   # preview what will be cleared
python scripts/reset_pipeline_data.py             # execute reset
```

This clears all supplier registrations, batches, raw/clean/quarantine tables, field mappings, and rule associations. It does **not** touch the validation/transformation rule scripts.

### Step 2 — Seed API Keys

Edit `.env`:
```env
CLAUDE_API_KEY=sk-ant-...
GROQ_API_KEY=gsk_...
OLLAMA_MODEL=llama3.1:8b
```

Then restart the multi-agent container to pick up the new keys:
```bash
docker compose restart multi-agent-module
```

### Step 3 — Test Run (sampled data, one combination)

Validate the end-to-end flow with a small dataset before full run:

```bash
# One combination, one supplier, sampled data
python scripts/phase2_run.py \
  --phase all \
  --test \
  --combo claude_pipeline \
  --base-supplier quantfeed \
  --dry-run              # preview first

python scripts/phase2_run.py \
  --phase all \
  --test \
  --combo claude_pipeline \
  --base-supplier quantfeed
```

Expected: ~5-10 minutes. Check dashboard for results.

### Step 4 — Full AI Ingestion (all 72 combinations, sampled data)

Run all AI ingestions using sampled data first to validate rule quality cheaply:

```bash
python scripts/phase2_run.py --phase ai --test
```

Expected: 45-90 minutes (AI API calls are the bottleneck). Results saved to `scripts/phase2_ai_<timestamp>.json`.

Review: check `ai_execution_log` in the DB for token counts, costs, and rule mapping quality.

### Step 5 — Full Data Processing (sampled data)

```bash
python scripts/phase2_run.py --phase data --test --profile phase2_test
```

Expected: 20-40 minutes. Check ingestion dashboard for clean vs quarantine ratios per combination.

### Step 6 — Full Run (generated data — production volume)

After validating the sampled run:

```bash
# Reset again
python scripts/reset_pipeline_data.py

# Full AI ingestion (generated data)
python scripts/phase2_run.py --phase ai

# Full data processing
python scripts/phase2_run.py --phase data --profile phase2
```

Expected full run: 3-6 hours.

---

## What the Dashboards Will Show

### Ingestion Dashboard — New Comparison Tab

For each dataset, compare all 9 model+pattern combinations:

| Metric | Description |
|---|---|
| **Clean %** | % of records that passed all validation rules |
| **Quarantine %** | % of records flagged by at least one rule |
| **Accuracy score** | (TP+TN)/(TP+TN+2×FN+FP) — weighted, FN penalised 2× |
| **Rules mapped** | Number of rules the AI associated with this supplier |
| **Rules created** | New rules generated by the AI |
| **Field mappings** | Supplier fields mapped to Gold Zone fields |
| **AI tokens in/out** | Total tokens consumed by all agents |
| **Estimated cost** | USD cost for the AI ingestion phase |
| **AI duration** | Total time for AI ingestion (rule setup) |
| **Processing time** | Time for data processing + publish |

### Data Set Details Page (static data only)

Shows per-dataset facts that don't change across runs:
- File format, volume, year range
- Expected error rate (from ground truth)
- Error type descriptions (e.g. "field name remapping required")
- Data ambiguity level

---

## Token Cost Reference

| Model | Input (per 1M tokens) | Output (per 1M tokens) |
|---|---|---|
| Claude Sonnet 4.6 | $3.00 | $15.00 |
| Groq llama-3.3-70b | $0.59 | $0.79 |
| Ollama llama3.1:8b | $0.00 | $0.00 |

Typical per-supplier AI ingestion (one combination): ~2,000-8,000 tokens total.  
72 combinations × ~5,000 tokens avg = ~360,000 tokens total for Claude.  
Estimated total Claude cost: ~$2-5 for the full test run.

---

## Troubleshooting

**Ollama model not found:**
```bash
docker exec esu_ollama ollama pull llama3.1:8b
```

**Claude API rate limit (429):** The pipeline runs Claude combinations serially per group. If still hitting limits, reduce to `--data-workers 1` or add sleep between batches.

**AI ingestion job timeout:** Default timeout is 600s per job. Ollama on CPU may be slow. Increase `AI_INGEST_TIMEOUT` in `phase2_run.py` if needed.

**Supplier not found during data processing:** Run Phase A (AI ingestion) before Phase B. Phase A registers the suppliers.

**Field mapping empty → publish fails:** If FieldMappingAgent did not produce mappings, the publish step passes records through as-is. The Financial API handles missing fields gracefully (skips those records). Check `ai_execution_log` for `field_mappings_created = 0`.
