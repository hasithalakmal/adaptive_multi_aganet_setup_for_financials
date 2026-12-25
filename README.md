# ESU Adaptive Multi-Agent Financial Data Pipeline

A proof-of-concept multi-zone financial data pipeline that ingests supplier data files, cleans and validates them through a **Bronze → Silver → Gold** processing pipeline, and exposes clean financial data via a normalized API. A multi-agent AI module automates rule discovery and field mapping to reduce manual configuration.

---

## Architecture Overview

```
React UI (Next.js :3000)
      │
      ├──► Bronze Zone:  File Manager API       :8001
      │
      ├──► Silver Zone:
      │         ├── Validation Service          :8002
      │         ├── Transformation Service      :8003
      │         ├── Data Processor              :8004  ← orchestrator
      │         └── Multi-Agent Module          :8005  ← AI layer
      │
      └──► Gold Zone:    Financial API          :8006
                                │
                            MySQL :3306
```

---

## Prerequisites

| Tool | Minimum Version |
|---|---|
| Docker | 24.x |
| Docker Compose | v2.x (`docker compose` command) |
| (Optional) Anthropic / Groq API key | — |

> **Ollama users:** Install [Ollama](https://ollama.com) locally and pull your model before starting (`ollama pull llama3.2`). The multi-agent service reaches it via `host.docker.internal:11434`.

---

## Quick Start

### 1. Clone and configure

```bash
git clone <repo-url>
cd adaptive_multi_aganet_setup_for_financials

# Copy the environment template
cp .env.example .env

# Edit .env — at minimum set CLAUDE_API_KEY (or switch AGENT_TYPE to ollama/groq)
nano .env
```

### 2. Build and start all services

```bash
docker compose up --build
```

First run takes ~3–5 minutes to build images and initialise all databases. Once ready, open the app in your browser:

**http://localhost:3000**

| Service | URL |
|---|---|
| **Frontend UI** | http://localhost:3000 |
| File Manager API | http://localhost:8001/docs |
| Validation Service | http://localhost:8002/docs |
| Transformation Service | http://localhost:8003/docs |
| Data Processor | http://localhost:8004/docs |
| Multi-Agent Module | http://localhost:8005/docs |
| Financial API | http://localhost:8006/docs |

### 3. Day-to-day commands (without losing data)

Your data is stored in named Docker volumes (`mysql_data`, `file_store`, `ollama_data`) and is never lost unless you explicitly delete them.

```bash
# Start in background (preserves all data)
docker compose up -d

# Stop containers (keeps all data intact)
docker compose stop

# Rebuild after code changes (keeps all data)
docker compose up -d --build

# Rebuild a single service only
docker compose up -d --build multi-agent-module
```

### 4. Stop services

```bash
docker compose down           # ✅ safe — removes containers, keeps volumes
docker compose down -v        # ❌ deletes all data (mysql_data, file_store, ollama_data)
```

---

## Environment Variables

Copy `.env.example` to `.env` and fill in the values.

| Variable | Default | Description |
|---|---|---|
| `MYSQL_ROOT_PASSWORD` | `esu_root_pass` | MySQL root password |
| `MYSQL_USER` | `esu_user` | App database user |
| `MYSQL_PASSWORD` | `esu_pass` | App database password |
| `AGENT_TYPE` | `claude` | LLM backend: `claude` \| `ollama` \| `groq` |
| `COMMUNICATION_METHOD` | `pipeline` | Agent pattern: `pipeline` \| `centralized_planner` \| `peer_to_peer` |
| `CLAUDE_API_KEY` | _(empty)_ | Anthropic API key (required when `AGENT_TYPE=claude`) |
| `OLLAMA_BASE_URL` | `http://host.docker.internal:11434` | Ollama endpoint |
| `OLLAMA_MODEL` | `llama3.2` | Ollama model name |
| `GROQ_API_KEY` | _(empty)_ | Groq API key (required when `AGENT_TYPE=groq`) |
| `GROQ_MODEL` | `llama-3.3-70b-versatile` | Groq model name |

---

## Standard (Non-Docker) Setup

If you prefer to run services locally without Docker:

### Prerequisites

- Python 3.11+
- Node.js 20+
- MySQL 8.x running locally

### 1. Set up databases

```bash
mysql -u root -p < dbs/00_grants.sql
mysql -u root -p < dbs/file_manager_db.sql
mysql -u root -p < dbs/data_processor_db.sql
mysql -u root -p < dbs/validation_db.sql
mysql -u root -p < dbs/transformation_db.sql
```

### 2. Start each Python service

Run the following in separate terminals (or use a process manager like `tmux`):

```bash
# File Manager (port 8001)
cd services/file-manager
cp .env.example .env    # edit DATABASE_URL if needed
pip install -r requirements.txt
python main.py

# Validation Service (port 8002)
cd services/validation-service
cp .env.example .env
pip install -r requirements.txt
python main.py

# Transformation Service (port 8003)
cd services/transformation-service
cp .env.example .env
pip install -r requirements.txt
python main.py

# Data Processor (port 8004)
cd services/data-processor
cp .env.example .env
pip install -r requirements.txt
python main.py

# Multi-Agent Module (port 8005)
cd services/multi-agent-module
cp .env.example .env    # set CLAUDE_API_KEY / AGENT_TYPE
pip install -r requirements.txt
python main.py

# Financial API (port 8006)
cd services/financial-api
cp .env.example .env
pip install -r requirements.txt
python main.py
```

### 3. Start the frontend

```bash
cd services/frontend
cp .env.local.example .env.local
npm install
npm run dev
```

Open http://localhost:3000.

---

## Using the Application

### Workflow Overview

```
1. Batch Manager    → Create supplier + batch records
2. Rule Management  → Upload validation/transformation Python scripts
3. Ingest Data      → Upload file → Process → Handle quarantines → Publish
4. AI Ingestion     → (Optional) Let the AI agent handle steps 1-3 automatically
```

### Step 1 — Create a Supplier and Batch

1. Go to **Batch Manager → Create Supplier**, enter a supplier name (e.g. `Acme Corp`). The system generates a lowercase code automatically.
2. Go to **Create Batch**, select the supplier, and enter a batch ID (e.g. `BATCH-2024-001`).

### Step 2 — Add Validation / Transformation Rules

1. Go to **Rule Management → Add Validation**.
2. Enter a rule key (e.g. `not_null_check`), name, type (`SINGLE_FIELD`), and upload a Python script.

**Example validation script** (`not_null_check.py`):
```python
def process(*args):
    value = args[0]
    if value is None or str(value).strip() == "":
        return {"valid": False, "description": "Field must not be null or empty"}
    return {"valid": True, "description": "OK"}
```

**Example transformation script** (`trim_whitespace.py`):
```python
def process(*args):
    value = str(args[0]).strip() if args[0] is not None else None
    return {"outputs": {"value": value}}
```

3. Use **Associate Supplier Rules** to link rules to a supplier + country combination with an execution index.

### Step 3 — Ingest a Data File

1. Go to **Ingest Data → Upload File**, select your supplier/batch, and upload a file (CSV, XLSX, XLS, XML, PDF, or JPEG).
2. Go to **Process Data**, enter the batch DB ID and version (1), and click **Run Processing**. A pie chart shows clean vs quarantine split.
3. If there are quarantine records, go to **Handle Quarantines**:
   - Download the quarantine CSV
   - Add a `discard` or `bypass` column to rows, or fix the data values
   - Re-upload the corrected file
4. Go to **Publish Data** and click **Publish to Gold Zone** to forward clean records to the Financial API.

### Step 4 — AI Powered Ingestion (Optional)

1. Go to **AI Ingestion** and configure your LLM backend (Claude/Ollama/Groq) and communication pattern.
2. Select a supplier/batch, upload a file, and click **Run AI Ingestion**.
3. The agents will automatically: analyse the CSV schema → map existing rules to fields → generate new rule scripts for unmapped fields.
4. Poll the job status until `COMPLETED`, then review the generated rule mappings in the result JSON.

---

## Supported Input File Types

| Format | Notes |
|---|---|
| CSV | Direct column mapping |
| XLSX / XLS | First sheet used |
| XML | Flattened to tabular |
| PDF | Text extracted via `pdfplumber` |
| JPEG / JPG | OCR via `tesseract-ocr` |

All inputs are normalised to CSV with lowercase, underscore-separated column headers before processing.

---

## API Documentation

Each service exposes interactive Swagger UI at `/docs` and ReDoc at `/redoc`:

| Service | Swagger |
|---|---|
| File Manager | http://localhost:8001/docs |
| Validation Service | http://localhost:8002/docs |
| Transformation Service | http://localhost:8003/docs |
| Data Processor | http://localhost:8004/docs |
| Multi-Agent Module | http://localhost:8005/docs |
| Financial API | http://localhost:8006/docs |

---

## Project Structure

```
adaptive_multi_aganet_setup_for_financials/
├── docker-compose.yml         ← start everything with one command
├── .env.example               ← copy to .env and fill in secrets
├── dbs/                       ← MySQL schema SQL files
│   ├── 00_grants.sql          ← user creation + permissions (runs first)
│   ├── file_manager_db.sql
│   ├── data_processor_db.sql
│   ├── validation_db.sql
│   └── transformation_db.sql
├── design/
│   ├── api-specs/             ← OpenAPI 3.0 YAML specs
│   └── sequence-diagrams/     ← draw.io XML flow diagrams
└── services/
    ├── file-manager/          ← Bronze Zone  :8001
    ├── validation-service/    ← Silver Zone  :8002
    ├── transformation-service/← Silver Zone  :8003
    ├── data-processor/        ← Silver Zone  :8004  (orchestrator)
    ├── multi-agent-module/    ← Silver Zone  :8005  (AI layer)
    ├── financial-api/         ← Gold Zone    :8006
    └── frontend/              ← Next.js UI   :3000
```

---

## Sample Data

For testing, financial CSV datasets are available from:
- https://www.kaggle.com/datasets/rish59/financial-statements-of-major-companies2009-2023
- https://www.kaggle.com/datasets/pacificrm/financial-sheets

Download a CSV and use it in the **Ingest Data → Upload File** flow.

---

## Key Business Rules

1. Supplier codes are stored lowercase with underscores (e.g. `acme_corp`).
2. CSV column headers are normalised to lowercase + underscores on upload.
3. Python rule/transform scripts must expose a `process(*args)` function.
4. Transformation rules run before validation rules (ordered by `index_number`).
5. Quarantine correction: add `discard=true` (skip) or `bypass=true` (accept without re-validation) columns to the CSV before re-uploading.
6. Re-uploaded correction files use `version = previous_version + 1`.

---

## Troubleshooting

**MySQL is not ready yet** — The Python services have a `pool_pre_ping=True` setting and will retry connections. If a service exits on startup, run `docker compose up` again; MySQL needs ~20 seconds to initialise on first boot.

**`tesseract` not found (JPEG files)** — Tesseract is installed inside the `file-manager` Docker image automatically. For local setup, install it with `brew install tesseract` (macOS) or `apt install tesseract-ocr` (Ubuntu).

**Ollama connection refused** — Ensure Ollama is running locally (`ollama serve`) before starting Docker. The service connects via `host.docker.internal:11434` which maps to your Mac's localhost.

**Port already in use** — Change the host port in `docker-compose.yml` (e.g. `"18001:8001"`) for any conflicting service.

---
*Last updated: 2026-12-25*
