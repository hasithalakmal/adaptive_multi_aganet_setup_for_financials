# Phase 1 — Baseline Manual Pipeline

**Dissertation:** Adaptive Multi-Agent Coordination for Heterogeneous Financial Data Curation  
**Phase:** 1 of 3 — hand-crafted rule baseline  
**Goal:** Ingest all 8 synthetic supplier datasets through manually written validation and transformation rules, publish clean records to the Gold Zone, and view results in the ingestion dashboard.

The `profile_name = "phase1"` tag is stamped on every run so Phase 2 and Phase 3 results can be compared against this baseline in the same dashboard.

---

## Prerequisites

| Tool | Version | Purpose |
|------|---------|---------|
| Docker Desktop | ≥ 4.x | Runs MySQL + all 6 backend services + frontend |
| Python | ≥ 3.11 | Runs the seed and pipeline scripts from your host |
| pip packages | see below | `requests` for the scripts |

Install the two Python packages the scripts need:

```bash
pip install requests openpyxl
```

---

## Step 1 — Configure environment

Copy the root `.env.example` to `.env`:

```bash
cp .env.example .env
```

The defaults work as-is for Phase 1 (no LLM backend needed). The only values you may want to set:

```
# .env
MYSQL_ROOT_PASSWORD=esu_root_pass   # already set — matches seed script
MYSQL_USER=esu_user
MYSQL_PASSWORD=esu_pass
```

Leave the `AGENT_TYPE`, `CLAUDE_API_KEY`, `GROQ_API_KEY`, and `OLLAMA_*` vars blank for Phase 1.

---

## Step 2 — Start all services

```bash
docker compose up --build -d
```

This starts (in dependency order):

| Container | Service | Port |
|-----------|---------|------|
| `esu_mysql` | MySQL 8 + all 5 database schemas | 3306 |
| `esu_file_manager` | File Manager API (Bronze Zone) | 8001 |
| `esu_validation_service` | Validation Service | 8002 |
| `esu_transformation_service` | Transformation Service | 8003 |
| `esu_data_processor` | Data Processor (Silver Zone) | 8004 |
| `esu_financial_api` | Financial API (Gold Zone) | 8006 |
| `esu_frontend` | Next.js dashboard | 3000 |

> The Multi-Agent Module (port 8005) also starts but is **not used** in Phase 1.

**Wait ~60 seconds** for MySQL to initialise all schemas (watch with `docker compose logs -f mysql`). All services are healthy when you see `Uvicorn running on` in each service log.

### Verify services are up

```bash
curl -s http://localhost:8001/api/v1/health | python3 -m json.tool
curl -s http://localhost:8002/api/v1/health | python3 -m json.tool
curl -s http://localhost:8003/api/v1/health | python3 -m json.tool
curl -s http://localhost:8004/api/v1/health | python3 -m json.tool
curl -s http://localhost:8006/api/v1/health | python3 -m json.tool
```

Each should return `{"status": "ok"}`.

You can also browse Swagger UI for any service:

- File Manager: http://localhost:8001/docs
- Validation Service: http://localhost:8002/docs
- Data Processor: http://localhost:8004/docs
- Financial API: http://localhost:8006/docs

---

## Step 3 — Seed Phase 1 rules

This script registers all validation rules, transformation rules, and supplier-field mappings into the live services. It is **idempotent** — safe to run multiple times.

```bash
python scripts/seed_rules.py
```

Expected output (trimmed):

```
INFO [VS] Registered rule: not_null_check
INFO [VS] Registered rule: positive_value_check
INFO [VS] Registered rule: numeric_range_check
INFO [VS] Registered rule: year_range_check
INFO [VS] Registered rule: ticker_format_check
INFO [VS] Registered rule: gross_profit_consistency
INFO [VS] Registered rule: percentage_range_check
INFO [VS] Registered rule: balance_sheet_check
INFO [TS] Registered transformation: uppercase_ticker
INFO [TS] Registered transformation: trim_string
INFO [TS] Registered transformation: safe_parse_year
INFO [TS] Registered transformation: normalize_percentage
INFO [TS] Registered transformation: multiply_millions
INFO [DP] supplier_id=1 for quantfeed
INFO [DP] Registered 6 rules for supplier_id=1
INFO [DP] supplier_id=2 for northstar
INFO [DP] Registered 6 rules for supplier_id=2
... (all 8 suppliers)
INFO [DB] Seeded N field mapping rows
INFO === ESU Seed Rules — DONE ===
```

### What gets seeded

| Supplier | Rules registered | Key validations |
|----------|-----------------|-----------------|
| QuantFeed Global | 6 | ticker format, null company, year range, positive revenue & assets |
| NorthstarData Analytics | 6 | ticker format, null company, year range, positive revenue, margin % range |
| EuroMetrics Financial | 3 | null org name, positive assets, balance sheet identity |
| AsiaLink Pacific | 3 | null company name, positive turnover, safe year parse |
| PremiumFundamentals Pro | 8 | ticker format, null company, year range, positive revenue & assets, balance sheet check, tax rate range |
| EmergingEdge Market | 5 | null company, year range, positive assets, balance sheet check, null currency |
| AlphaReports Premium | 7 | ticker format, null company, year range, positive revenue, gross & net margin % |
| SnapshotDB Image Feed | 5 | null company, year range, positive assets & revenue, null currency |

---

## Step 4 — Run the Phase 1 data pipeline

This script uploads each supplier file to the File Manager, triggers processing in the Data Processor (validation + transformation), and publishes clean records to the Financial API. All runs are tagged `profile_name = "phase1"`.

**Dry run first** (no API calls, just resolves file paths):

```bash
python scripts/feed_pipeline.py --profile phase1 --dry-run
```

**Full run — all 8 suppliers, 47 files:**

```bash
python scripts/feed_pipeline.py --profile phase1
```

> QuantFeed processes ~1M rows/file and runs serially to avoid DB overload. Expect **3–5 hours** for a complete run on a standard laptop. The other 7 suppliers run in parallel with 3 workers and finish in **30–60 minutes**.

**Run a single supplier first** to verify the pipeline end-to-end before committing to the full run:

```bash
python scripts/feed_pipeline.py --profile phase1 --supplier northstar
```

NorthstarData (~500K rows × 6 files) completes in ~20 minutes and gives a good representative result.

### What the pipeline does per file

```
1. File Manager  — create/get supplier + batch → upload file → convert to CSV
2. Data Processor — create/get supplier + batch → process:
     a. Load CSV row-by-row from File Manager
     b. Apply validation rules in index_number order
     c. Apply transformation rules in index_number order
     d. Route each row → clean_data or quarantine_data table
3. Data Processor  — publish: send clean records to Financial API (marks as PUBLISHED)
4. Financial API   — persist to Gold Zone (esu_financial_db)
```

### Summary table (printed at end of run)

```
Supplier               Batch  Status         Records  Cleaned%  Published  Upload_ms  Process_ms  Publish_ms  Total_ms
---------------------- ------ -------------- -------- --------- ---------- ---------- ----------- ----------- --------
northstar              2019   DONE           498432   92.3%        460013      12340      182001        4301   198642
...
```

Results are also saved to `scripts/pipeline_run_phase1_<timestamp>.json` for later reference.

---

## Step 5 — View results in the dashboard

Open the ingestion dashboard:

```
http://localhost:3000/ingestion-dashboard
```

Use the **Phase 1** filter (profile = `phase1`) at the top of the page.

### Dashboard sub-pages

| Page | What it shows |
|------|--------------|
| **Summary** | Total companies, total records published, records by supplier (pie chart), clean vs quarantine breakdown |
| **Batches** | Per-batch detail: supplier, year, total records, clean count, quarantine count, status |
| **Timeline** | Record count by supplier × fiscal year (bar chart) |
| **Audit** | Step-by-step processing trace per batch: upload → process → publish timing |

### Phase 1 baseline metrics to record

After the full run, note these values from the dashboard — they become the **ground truth** for Phase 2 Rule Identification Accuracy (RIA):

| Metric | Where to find it | Notes |
|--------|-----------------|-------|
| Clean % per supplier | Summary → pie/bar | Should match injected error rates (QuantFeed ~97%, SnapshotDB ~75%) |
| Total published records | Summary → header card | Compare against ~18.2M expected total |
| Rules applied per supplier | Seeded in Step 3 | Document in Table 3.6 of dissertation |
| Processing time per batch | Audit page | Captures manual pipeline latency for comparison |

---

## Phase tagging and cross-phase comparisons

Every run is tagged with `profile_name`. The dashboard API supports filtering by profile:

```
GET http://localhost:8006/api/v1/dashboard/summary?profile=phase1
GET http://localhost:8006/api/v1/dashboard/summary?profile=phase2   ← available after Phase 2
GET http://localhost:8006/api/v1/dashboard/summary?profile=phase3   ← available after Phase 3
```

When Phase 2 completes, you can compare RIA, clean %, and record counts side by side from the same database by selecting different profiles in the dashboard filter. No data migration is needed.

---

## Troubleshooting

### Services not responding

```bash
docker compose ps           # check all containers are Up
docker compose logs file-manager --tail=50
docker compose logs data-processor --tail=50
```

### MySQL not ready yet

Wait for this line in `docker compose logs mysql`:
```
ready for connections
```
Then re-run the health checks.

### Seed script: `Connection refused`

The seed script connects to `localhost:8002–8004`. Make sure Docker port mappings are active:

```bash
docker compose ps | grep -E "8002|8003|8004"
```

### Pipeline: `FILE_NOT_FOUND` for a supplier

Check the generated data directory exists:

```bash
ls raw_data/generated/<supplier_name>/
```

All 47 files should be present. If a folder is empty, re-run the data generator:

```bash
python raw_data/generate_test_data.py
```

### Reset to clean state

To wipe all data and start fresh:

```bash
docker compose down -v       # removes mysql_data and file_store volumes
docker compose up --build -d
# then re-run Step 3 and Step 4
```

---

## File reference

| File | Purpose |
|------|---------|
| `scripts/seed_rules.py` | Seeds all 8 validation rules, 5 transformation rules, and per-supplier associations |
| `scripts/feed_pipeline.py` | Drives upload → process → publish for all 47 files |
| `raw_data/generated/` | Synthetic supplier datasets (8 suppliers, 47 files, ~18.2M rows) |
| `dbs/` | SQL init scripts loaded by Docker at first start |
| `docker-compose.yml` | Full service stack definition |
| `.env.example` | Environment variable template |

---

## What comes next

| Phase | Action |
|-------|--------|
| **Phase 2** | Run `feed_pipeline.py --profile phase2` after configuring each of the 9 LLM + pattern combinations in the Multi-Agent Module. RIA = Phase 2 clean rules ∩ Phase 1 ground truth / Phase 1 total rules. |
| **Phase 3** | Train adaptive selector on Phase 2 results. Run with `--profile phase3` on held-out supplier. |
