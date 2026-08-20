# ESU Adaptive Multi-Agent Financial Data Pipeline

## Project Overview

A proof-of-concept multi-zone financial data pipeline that ingests supplier data files, cleans and validates them through a bronze → silver → gold pipeline, and exposes clean financial data via a normalized API. A multi-agent AI module automates rule discovery and mapping to reduce manual configuration.

No authentication is required (POC). All services communicate via REST APIs.

---

## Architecture: Zone-Based Data Pipeline

```
React UI (Next.js)
      │
      ├──► Bronze Zone: File Manager API         (port 8001)
      │         └── esu_file_manager_db
      │         └── File Store (local filesystem)
      │
      ├──► Silver Zone: Data Processor API       (port 8004)
      │         ├── Validation Service           (port 8002)
      │         │       └── esu_validation_db
      │         │       └── /rule_scripts/ (python files)
      │         ├── Transformation Service       (port 8003)
      │         │       └── esu_transformation_db
      │         │       └── /transform_scripts/ (python files)
      │         ├── Data Processor               (port 8004)
      │         │       └── esu_data_processor_db
      │         └── Multi-Agent Module           (port 8005)
      │
      └──► Gold Zone: Financial API              (port 8006)
                └── esu_financial_db (TBD)
```

Reference diagram: `design/adaptive_multi_aganet_setup_for_financials.drawio.xml`

---

## Component Descriptions

### Bronze Zone

#### File Manager API (`services/file-manager/`)
- Accepts file uploads: `csv`, `xlsx`, `xls`, `xml`, `pdf`, `jpeg`
- Uses strategy pattern (Read → Transform → Load):
  - **Reader**: selects reader based on input file type
  - **Transformer**: converts content to pandas DataFrame
  - **Loader**: writes DataFrame to CSV; normalizes column headers (lowercase, spaces → underscore)
- Stores original file and converted CSV on filesystem
- Records paths in `supplier_batch_input`
- Serves output files for download
- On request from Data Processor: stores clean/quarantine CSVs and records in `supplier_batch_output`
- Database: `esu_file_manager_db`
- File store root: `services/file-manager/file_store/`

### Silver Zone

#### Validation Service (`services/validation-service/`)
- Stores validation rules in `esu_validation_db`
- Rule types:
  - `SINGLE_FIELD`: one input param
  - `MULTI_FIELD`: multiple input params
  - `MULTI_RAW`: one input param of type `DATA_FRAME`
- Python rule files stored in `services/validation-service/rule_scripts/`
- File named after `rule_key` (e.g., `not_null_check.py`)
- Every rule file must expose `process(*args)` method
- Execute endpoint dynamically imports and calls `process()` with supplied values
- Returns: `{ "valid": bool, "description": str }`
- Database: `esu_validation_db`

#### Transformation Service (`services/transformation-service/`)
- Stores transformation rules in `esu_transformation_db`
- Rule types: `SINGLE_FIELD`, `MULTI_FIELD`
- Python transform files stored in `services/transformation-service/transform_scripts/`
- File named after `transformation_key`
- Every transform file must expose `process(*args)` method
- Execute endpoint dynamically imports and calls `process()` with supplied values
- Returns: `{ "outputs": { "field_name": transformed_value, ... } }`
- Database: `esu_transformation_db`

#### Data Processor (`services/data-processor/`)
- Orchestration service — drives the entire processing workflow
- Reads CSV from File Manager via REST
- Dynamically creates supplier-specific tables if missing:
  - `<supplier>_raw_data`
  - `<supplier>_clean_data`
  - `<supplier>_quarantine_data`
  - `<supplier>_error_data`
- Column type rules: `varchar(1000)` unless max field value > 500 chars → use `text`
- Processes each row: calls Validation Service + Transformation Service per rule
- Routes records to clean or quarantine tables
- Orchestrates quarantine correction workflow (discard / bypass / re-validate)
- Triggers File Manager to store output CSVs
- Publishes READY clean records to Financial API; marks them PUBLISHED
- Database: `esu_data_processor_db`

#### Multi-Agent Module (`services/multi-agent-module/`)
- Optional automation layer (project works without it)
- Three tasks automated by configurable agents:
  1. **Schema Agent**: reads Bronze CSV headers, creates 4 supplier tables if missing
  2. **Rule Mapper Agent**: fetches all validation + transformation rules, uses LLM to decide which rules apply to which fields
  3. **Rule Writer Agent**: persists decisions to `supplier_rule_association` + `supplier_rule_params`
- Configurable LLM backend: `claude` | `ollama` | `groq`
- Configurable communication pattern: `centralized_planner` | `pipeline` | `peer_to_peer`
- Database: `esu_data_processor_db` (shared with Data Processor)

### Gold Zone

#### Financial API (`services/financial-api/`)
- Receives clean data from Data Processor (publish flow)
- Normalizes and persists to `esu_financial_db`
- Schema TBD (to be provided separately)
- For now: stub endpoint that accepts data and returns success

---

## Databases

| Database | Service | Tables |
|---|---|---|
| `esu_file_manager_db` | File Manager | `suppliers`, `supplier_batch`, `supplier_batch_input`, `supplier_batch_output` |
| `esu_data_processor_db` | Data Processor | `suppliers`, `supplier_batch`, `supplier_rule_association`, `supplier_rule_params`, `<supplier>_raw_data`, `<supplier>_clean_data`, `<supplier>_quarantine_data`, `<supplier>_error_data` |
| `esu_validation_db` | Validation Service | `rules`, `method_params`, `rule_inputs` |
| `esu_transformation_db` | Transformation Service | `transformations`, `method_params`, `transformation_inputs`, `transformation_outputs` |
| `esu_financial_db` | Financial API | TBD |

SQL schema files: `dbs/` (`file_manager_db.sql`, `data_processor_db.sql`, `validation_db.sql`, `transformation_db.sql`)

### Schema Notes
All enum values are already correct in the provided SQL:
- `sample_raw_data.status`: `ENUM('READY','CLEANED','QUARANTINE','DISCARD')` ✓
- `sample_quarantine_data.status`: `ENUM('PENDING','FIXED','DISCARD','NOT_FIXED','ACCEPTED')` ✓

One fix applied to `data_processor_db.sql`:
- `suppliers.id` — added `AUTO_INCREMENT` and `UNIQUE KEY supplier_code_UNIQUE` (was missing from the dump)

---

## Technology Stack

| Layer | Technology |
|---|---|
| Frontend | Next.js 14 (App Router), React 18, React Hooks, TanStack Table (data tables), Recharts (pie charts), Tailwind CSS |
| BFF | Next.js API Routes |
| Backend Services | Python 3.11+, FastAPI, SQLAlchemy, Pydantic, Pandas |
| Swagger | FastAPI built-in (`/docs`, `/redoc`) |
| Database | MySQL 8.x |
| File Storage | Local filesystem (configurable root per service) |
| Multi-Agent LLM | Anthropic Claude SDK / Ollama / Groq SDK |
| Package Management | pip + requirements.txt per service |

---

## Directory Structure (Target)

```
adaptive_multi_agent_setup_for_financials/
├── CLAUDE.md
├── IMPLEMENTATION_PLAN.md
├── dbs/
│   ├── esu_file_manager.sql
│   ├── esu_data_processor.sql
│   ├── esu_validation_db.sql
│   └── esu_transformation_db.sql
├── design/
│   ├── adaptive_multi_aganet_setup_for_financials.drawio.xml
│   ├── api-specs/
│   │   ├── file-manager-api.yaml
│   │   ├── validation-service-api.yaml
│   │   ├── transformation-service-api.yaml
│   │   ├── data-processor-api.yaml
│   │   ├── multi-agent-api.yaml
│   │   └── financial-api.yaml
│   └── sequence-diagrams/
│       ├── 01-batch-manager.drawio.xml
│       ├── 02-rule-management.drawio.xml
│       ├── 03-upload-file.drawio.xml
│       ├── 04-process-data.drawio.xml
│       ├── 05-handle-quarantine.drawio.xml
│       └── 06-ai-ingestion.drawio.xml
└── services/
    ├── frontend/                    # Next.js 14
    │   ├── app/
    │   │   ├── layout.tsx
    │   │   ├── page.tsx
    │   │   └── (routes)/
    │   │       ├── batch-manager/
    │   │       ├── rule-management/
    │   │       ├── ingest-data/
    │   │       └── ai-ingestion/
    │   ├── components/
    │   │   ├── layout/Sidebar.tsx
    │   │   ├── tables/DataTable.tsx
    │   │   └── charts/PieChart.tsx
    │   └── lib/api/               # API client functions
    ├── file-manager/
    │   ├── main.py
    │   ├── requirements.txt
    │   ├── routers/
    │   ├── services/
    │   │   ├── readers/           # csv_reader, xlsx_reader, xml_reader, pdf_reader, jpeg_reader
    │   │   ├── transformers/      # strategy pattern transformers
    │   │   └── loaders/
    │   ├── models/
    │   ├── database.py
    │   └── file_store/            # uploaded + converted files
    ├── validation-service/
    │   ├── main.py
    │   ├── requirements.txt
    │   ├── routers/
    │   ├── services/
    │   ├── models/
    │   ├── database.py
    │   └── rule_scripts/          # uploaded python rule files
    ├── transformation-service/
    │   ├── main.py
    │   ├── requirements.txt
    │   ├── routers/
    │   ├── services/
    │   ├── models/
    │   ├── database.py
    │   └── transform_scripts/     # uploaded python transform files
    ├── data-processor/
    │   ├── main.py
    │   ├── requirements.txt
    │   ├── routers/
    │   ├── services/
    │   │   ├── table_factory.py   # dynamic table creation
    │   │   ├── process_engine.py  # orchestration logic
    │   │   └── correction_engine.py
    │   ├── models/
    │   └── database.py
    ├── multi-agent-module/
    │   ├── main.py
    │   ├── requirements.txt
    │   ├── agents/
    │   │   ├── schema_agent.py
    │   │   ├── rule_mapper_agent.py
    │   │   └── rule_writer_agent.py
    │   ├── orchestrators/
    │   │   ├── centralized_planner.py
    │   │   ├── pipeline.py
    │   │   └── peer_to_peer.py
    │   ├── llm_clients/
    │   │   ├── claude_client.py
    │   │   ├── ollama_client.py
    │   │   └── groq_client.py
    │   └── config.py
    └── financial-api/
        ├── main.py
        ├── requirements.txt
        ├── routers/
        ├── models/
        └── database.py
```

---

## Service Ports

| Service | Port |
|---|---|
| React Frontend (Next.js) | 3000 |
| File Manager API | 8001 |
| Validation Service | 8002 |
| Transformation Service | 8003 |
| Data Processor | 8004 |
| Multi-Agent Module | 8005 |
| Financial API | 8006 |
| MySQL | 3306 |

---

## API Conventions

- Base path: `/api/v1/`
- All endpoints return JSON
- Error responses: `{ "error": str, "detail": str }`
- File uploads: `multipart/form-data`
- File downloads: `application/octet-stream` with `Content-Disposition: attachment`
- All services expose Swagger UI at `GET /docs` and ReDoc at `GET /redoc`
- All services expose `GET /api/v1/health`

---

## File Storage Layout

```
services/file-manager/file_store/
├── inputs/
│   └── <supplier_batch_id>/<version_id>/
│       ├── original.<ext>        # original uploaded file
│       └── converted.csv         # normalized CSV output
└── outputs/
    └── <supplier_batch_id>/<version_id>/
        ├── clean_data.csv
        └── quarantine_data.csv

services/validation-service/rule_scripts/
└── <rule_key>.py

services/transformation-service/transform_scripts/
└── <transformation_key>.py
```

---

## Key Business Rules

1. Supplier codes are always stored lowercase.
2. CSV column headers are always lowercase with underscores (no spaces).
3. `<supplier>_raw_data` uses `varchar(1000)` for data fields; `text` if any value exceeds 500 characters.
4. Quarantine file includes `discard` and `bypass` boolean columns (both default `false`).
5. When re-uploading a corrected quarantine file, the version is always `previous_version + 1`.
6. Python rule/transform files always expose a `process(*args)` entry point.
7. Rule execution order follows `supplier_rule_association.index_number`.
8. Transformations are applied before writing to clean/quarantine tables (store transformed values, not raw).
9. Multi-Agent Module does not block the rest of the pipeline — it only automates steps 1–3 of the processing setup.

---

## React UI Navigation Structure

```
Sidebar
├── Batch Manager
│   ├── Create Supplier
│   ├── Create Batch
│   └── View Supplier Batches
├── Rule Management
│   ├── Add Validation
│   ├── Add Transformation
│   ├── View Validations
│   ├── View Transformations
│   └── Associate Supplier Rules
├── Ingest Data Batch
│   ├── Upload File
│   ├── Process Data
│   ├── Handle Quarantines
│   └── Publish Data
└── AI Powered Ingestion
    └── Upload File (multi-agent flow)
```

---

## Multi-Agent Configuration

### Agent Types
| Key | Provider |
|---|---|
| `claude` | Anthropic Claude API (claude-sonnet-4-6) |
| `ollama` | Ollama local inference |
| `groq` | Groq cloud API |

### Communication Patterns
| Key | Description |
|---|---|
| `centralized_planner` | Single orchestrator agent delegates tasks to specialist sub-agents |
| `pipeline` | Agents run sequentially; each passes output to next |
| `peer_to_peer` | Agents communicate directly with each other without central coordinator |

### Agent Roles
| Agent | Responsibility |
|---|---|
| Schema Agent | Reads CSV headers, creates 4 supplier-specific tables if missing |
| Rule Mapper Agent | Matches available rules to CSV fields using LLM reasoning |
| Rule Writer Agent | Persists rule associations to `supplier_rule_association` + `supplier_rule_params` |

---

## Implementation Phases

See `IMPLEMENTATION_PLAN.md` for detailed phase-by-phase implementation steps.

## API Specifications

See `design/api-specs/` for OpenAPI 3.0 YAML specs for each service.

## Sequence Diagrams

See `design/sequence-diagrams/` for draw.io XML sequence diagrams covering each user flow.
