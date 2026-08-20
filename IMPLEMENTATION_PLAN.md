# Implementation Plan — ESU Adaptive Multi-Agent Financial Data Pipeline

## Overview

This plan breaks the project into 7 phases. Each phase is self-contained and testable before moving to the next. The frontend is developed in Phase 5 alongside backend phases, using stub responses where services are not yet complete.

---

## Phase 0: Project Setup and Infrastructure

**Goal**: establish repo structure, databases, and service scaffolding.

### Steps
1. Create directory structure as defined in CLAUDE.md
2. Set up MySQL databases by executing all SQL files in `dbs/`
   - `data_processor_db.sql` has been patched: `suppliers.id` now has `AUTO_INCREMENT` and a unique key on `supplier_code`
   - All enums are already correct — no further schema changes needed
3. Create `requirements.txt` for each Python service:
   - FastAPI, uvicorn, SQLAlchemy, PyMySQL, pandas, python-multipart, pydantic
   - Service-specific extras noted in each phase
4. Create `main.py` scaffold for each FastAPI service with health endpoint and CORS enabled
5. Initialize Next.js project for frontend (`npx create-next-app@14 frontend --typescript --tailwind --app`)
6. Confirm all services start on their respective ports

**Deliverable**: All services return `{ "status": "ok" }` from `GET /api/v1/health`

---

## Phase 1: Bronze Zone — File Manager API

**Port**: 8001  
**Database**: `esu_file_manager_db`  
**Spec**: `design/api-specs/file-manager-api.yaml`

### Steps

#### 1.1 Database models (SQLAlchemy)
- `Supplier`, `SupplierBatch`, `SupplierBatchInput`, `SupplierBatchOutput`

#### 1.2 Supplier and Batch endpoints
- `POST /api/v1/suppliers` — create supplier (lowercase)
- `GET /api/v1/suppliers` — list suppliers
- `POST /api/v1/supplier-batches` — create batch
- `GET /api/v1/supplier-batches` — list batches

#### 1.3 File upload pipeline (strategy pattern)
Directory: `services/file-manager/services/`

**Readers** (`readers/`)
- `BaseReader` (abstract)
- `CsvReader` — pandas `read_csv`
- `XlsxReader` / `XlsReader` — pandas `read_excel`
- `XmlReader` — `xml.etree.ElementTree` → DataFrame
- `PdfReader` — `pdfplumber` → extract tables → DataFrame
- `JpegReader` — `pytesseract` + `PIL` → OCR table → DataFrame
- `ReaderFactory.get_reader(file_type)` → returns correct reader

**Transformers** (`transformers/`)
- `BaseTransformer` (abstract)
- One transformer per type (delegates to reader's DataFrame output and normalizes)
- Header normalization: `col.strip().lower().replace(' ', '_')`

**Loader** (`loaders/loader.py`)
- Takes DataFrame, writes to CSV at target path
- Applies header normalization

#### 1.4 Upload endpoint
`POST /api/v1/upload` (multipart)
- Fields: `file`, `supplier_batch_id` (int), `version_id` (int), `notes` (str), `file_type` (enum)
- Save original file: `file_store/inputs/<batch_id>/<version_id>/original.<ext>`
- Convert: save CSV to `file_store/inputs/<batch_id>/<version_id>/converted.csv`
- Insert `supplier_batch_input` record

#### 1.5 Batch input query endpoints
- `GET /api/v1/supplier-batch-inputs?supplier_batch_id=&version_id=`
- `GET /api/v1/supplier-batch-inputs/{supplier_batch_id}/{version_id}`

#### 1.6 Output storage endpoints (called by Data Processor)
- `POST /api/v1/store-output` — receives clean/quarantine DataFrames as JSON, writes CSVs, inserts `supplier_batch_output`
- `GET /api/v1/supplier-batch-outputs/{supplier_batch_id}/{version_id}`

#### 1.7 Download endpoints
- `GET /api/v1/download/clean/{supplier_batch_id}/{version_id}` — stream CSV file
- `GET /api/v1/download/quarantine/{supplier_batch_id}/{version_id}` — stream CSV file

**Additional pip packages**: `pdfplumber`, `pytesseract`, `Pillow`, `openpyxl`, `xlrd`

---

## Phase 2: Silver Zone — Validation Service

**Port**: 8002  
**Database**: `esu_validation_db`  
**Spec**: `design/api-specs/validation-service-api.yaml`

### Steps

#### 2.1 Database models
- `MethodParam`, `Rule`, `RuleInput`

#### 2.2 Rule management endpoints
- `POST /api/v1/rules` (multipart) — accepts form fields + `.py` file
  - Validate `rule_key` is unique
  - `SINGLE_FIELD`: exactly 1 input param allowed
  - `MULTI_FIELD`: multiple input params allowed
  - `MULTI_RAW`: exactly 1 param, must be `DATA_FRAME` type
  - Save file as `rule_scripts/<rule_key>.py`
  - Store path in `rules.rule_file_path`
  - Insert `method_params`, `rule_inputs` records
- `GET /api/v1/rules` — list all rules with params joined
- `GET /api/v1/rules/{rule_key}` — get rule detail
- `DELETE /api/v1/rules/{rule_id}` — soft-support for cleanup

#### 2.3 Rule execution endpoint
`POST /api/v1/execute`
```json
{
  "rule_key": "not_null_check",
  "inputs": { "value": "some_text" }
}
```
- Load `rule_file_path` from DB
- `importlib.util.spec_from_file_location` → dynamic import
- Call `module.process(**inputs)`
- Return `{ "valid": bool, "description": str }`

**Notes**:
- Execution must be safe — sandbox in a try/except block
- Log errors; return `{ "valid": false, "description": "execution error: <msg>" }` on failure

---

## Phase 3: Silver Zone — Transformation Service

**Port**: 8003  
**Database**: `esu_transformation_db`  
**Spec**: `design/api-specs/transformation-service-api.yaml`

### Steps

#### 3.1 Database models
- `MethodParam`, `Transformation`, `TransformationInput`, `TransformationOutput`

#### 3.2 Transformation management endpoints
- `POST /api/v1/transformations` (multipart) — similar to validation
  - `SINGLE_FIELD`: 1 input param
  - `MULTI_FIELD`: multiple input params
  - Both can have output params
  - Save file as `transform_scripts/<transformation_key>.py`
- `GET /api/v1/transformations` — list all with params
- `GET /api/v1/transformations/{transformation_key}` — detail

#### 3.3 Transformation execution endpoint
`POST /api/v1/execute`
```json
{
  "transformation_key": "trim_and_upper",
  "inputs": { "value": "  hello world  " }
}
```
- Dynamic import + `module.process(**inputs)`
- Return `{ "outputs": { "output_field_name": transformed_value } }`

---

## Phase 4: Silver Zone — Data Processor

**Port**: 8004  
**Database**: `esu_data_processor_db`  
**Spec**: `design/api-specs/data-processor-api.yaml`

### Steps

#### 4.1 Database models
- `Supplier`, `SupplierBatch`, `SupplierRuleAssociation`, `SupplierRuleParams`
- Dynamic table access via SQLAlchemy `text()` + `Table` reflection

#### 4.2 Supplier and Batch endpoints (mirrors File Manager)
- `POST /api/v1/suppliers`
- `GET /api/v1/suppliers`
- `POST /api/v1/supplier-batches`
- `GET /api/v1/supplier-batches`

#### 4.3 Supplier rule association endpoints
- `POST /api/v1/supplier-rules` — save rule associations + params
- `GET /api/v1/supplier-rules/{supplier_id}/{country}` — list rules ordered by index_number

#### 4.4 Dynamic table factory (`services/table_factory.py`)
```
create_supplier_tables(supplier_name, columns, engine)
```
- Checks existence of `<supplier>_raw_data`, `_clean_data`, `_quarantine_data`, `_error_data`
- Creates missing tables following the sample table structure
- Column type determination: scan CSV values → if max_len > 500 → `TEXT`, else `VARCHAR(1000)`
- Error table is always the same structure regardless of supplier

#### 4.5 Main processing endpoint (`POST /api/v1/process`)
Input: `{ "supplier_batch_id": int, "version_id": int }`

Processing flow:
1. Call File Manager: `GET /api/v1/supplier-batch-inputs/{batch_id}/{version_id}` → get CSV path
2. Read CSV into DataFrame
3. Run `table_factory.create_supplier_tables()` if needed
4. Insert all rows into `<supplier>_raw_data` with status `READY`
5. Fetch `supplier_rule_association` + `supplier_rule_params` for supplier + country
6. For each row:
   a. Apply transformations (ordered by index): call Transformation Service `POST /api/v1/execute`
   b. Apply validations (ordered by index): call Validation Service `POST /api/v1/execute`
   c. If all validations pass → insert to `<supplier>_clean_data` (READY), update raw status → CLEANED
   d. If any validation fails → insert to `<supplier>_quarantine_data` (PENDING) + `<supplier>_error_data`, update raw status → QUARANTINE
7. Call File Manager `POST /api/v1/store-output` with clean + quarantine DataFrames
8. Return processing summary: `{ total, cleaned, quarantine, error_breakdown }`

#### 4.6 Results and data retrieval endpoints
- `GET /api/v1/results/{supplier_batch_id}/{version_id}` — summary counts + error breakdown
- `GET /api/v1/clean-data/{supplier_batch_id}/{version_id}` — paginated clean records
- `GET /api/v1/quarantine-data/{supplier_batch_id}/{version_id}` — paginated quarantine records

#### 4.7 Correction processing endpoint (`POST /api/v1/process-correction`)
Input: `{ "supplier_batch_id": int, "version_id": int }`

Flow (per row in re-uploaded CSV):
- `discard=true`: mark `<supplier>_raw_data` → DISCARD; mark previous quarantine → DISCARD
- `bypass=true`: mark raw → CLEANED; insert to `<supplier>_clean_data` directly; mark previous quarantine → ACCEPTED; set `clean_data_reference`
- Both false: re-run validation pipeline
  - All pass → insert to clean table, mark previous quarantine → FIXED with `clean_data_reference`
  - Any fail → new quarantine + new errors; mark previous quarantine → NOT_FIXED with `new_quarantine_reference`

#### 4.8 Publish endpoint
`PUT /api/v1/publish/{supplier_batch_id}`
- Reads all READY records from `<supplier>_clean_data`
- Sends to Financial API: `POST /api/v1/publish`
- On success: update all sent records → PUBLISHED

---

## Phase 5: React Frontend (Next.js)

**Port**: 3000  
**Spec**: No swagger — Next.js BFF API routes proxy backend calls

### Steps

#### 5.1 Project scaffold
- `npx create-next-app@14 services/frontend --typescript --tailwind --app`
- Install: `@tanstack/react-table`, `recharts`, `axios`, `react-hook-form`, `react-select`

#### 5.2 Layout
- `components/layout/Sidebar.tsx` — collapsible left navigation
- `components/layout/MainLayout.tsx` — sidebar + content area
- `app/layout.tsx` — wraps all pages with MainLayout

#### 5.3 Batch Manager pages
- `/batch-manager/create-supplier` — form: supplier_name → POST both File Manager + Data Processor `/api/v1/suppliers`
- `/batch-manager/create-batch` — form: supplier dropdown, batch_id text, country (3-char) → POST both services `/api/v1/supplier-batches`
- `/batch-manager/view-batches` — searchable DataTable of supplier batches

#### 5.4 Rule Management pages
- `/rule-management/add-validation` — form with dynamic params (SINGLE_FIELD/MULTI_FIELD/MULTI_RAW handling) + python file upload
- `/rule-management/add-transformation` — similar form + output params section + python file upload
- `/rule-management/view-validations` — DataTable from GET /api/v1/rules
- `/rule-management/view-transformations` — DataTable from GET /api/v1/transformations
- `/rule-management/associate-rules` — supplier dropdown + country field + dynamic ordered list of rule items (type dropdown → rule key dropdown → input/output field text boxes)

#### 5.5 Ingest Data Batch pages
- `/ingest-data/upload-file` — supplier batch dropdown, version_id number input, notes textarea, file upload (accepted types: csv/xlsx/xls/xml/pdf/jpeg)
- `/ingest-data/process-data`:
  - Form: supplier batch dropdown + version_id
  - Check if already processed (raw_data exists) → show results immediately
  - If not: show "Process Data" button → trigger POST /api/v1/process
  - After processing: pie charts (clean vs quarantine), error breakdown pie chart, clean data table + quarantine data table, CSV download buttons
- `/ingest-data/handle-quarantines`:
  - Form: batch dropdown + version_id → submit checks `supplier_batch_output`, downloads quarantine CSV
  - Upload section: re-upload corrected file → new version → trigger `/api/v1/process-correction`
  - Show correction results: counts
- `/ingest-data/publish-data` — supplier batch dropdown + "Publish" button → PUT /api/v1/publish/{batch_id}

#### 5.6 AI Powered Ingestion page
- `/ai-ingestion` — "Coming Soon" placeholder with file upload form stubbed out

#### 5.7 BFF API Routes (`app/api/`)
- All external service calls go through Next.js API routes
- Handles CORS, error formatting, and request proxying

---

## Phase 6: Multi-Agent Module

**Port**: 8005  
**Spec**: `design/api-specs/multi-agent-api.yaml`

### Steps

#### 6.1 Configuration system (`config.py`)
- Store in DB or config file: `agent_type`, `communication_method`
- Environment variables override: `AGENT_TYPE`, `COMMUNICATION_METHOD`, `CLAUDE_API_KEY`, `OLLAMA_BASE_URL`, `GROQ_API_KEY`

#### 6.2 LLM Client abstraction (`llm_clients/`)
```python
class BaseLLMClient:
    def chat(self, messages: list[dict]) -> str: ...
```
- `ClaudeClient` — uses `anthropic` SDK, model `claude-sonnet-4-6`
- `OllamaClient` — uses `ollama` python package
- `GroqClient` — uses `groq` SDK
- `LLMClientFactory.get_client(agent_type)` → returns client

#### 6.3 Agent implementations (`agents/`)

**SchemaAgent**
- Input: `supplier_batch_id`, `version_id`
- Calls File Manager to get CSV path
- Reads CSV headers
- Calls Data Processor `POST /api/v1/create-tables` (internal endpoint) to create 4 tables

**RuleMapperAgent**
- Input: supplier_id, country, CSV column names
- Fetches all validation rules from Validation Service
- Fetches all transformation rules from Transformation Service
- Uses LLM to produce: `[{ "rule_key": str, "type": "VALIDATE"|"TRANSFORM", "input_fields": [str], "output_fields": [str] }]`
- LLM prompt: structured with rules list + CSV columns + instructions

**RuleWriterAgent**
- Input: rule mapping output from RuleMapperAgent
- Calls Data Processor `POST /api/v1/supplier-rules` to persist associations

#### 6.4 Orchestrators (`orchestrators/`)

**CentralizedPlanner**
- Orchestrator LLM decides which agent to call and in what order
- Agents report back to orchestrator

**Pipeline**
- SchemaAgent → RuleMapperAgent → RuleWriterAgent (fixed sequence)
- Each step's output is input to next step

**PeerToPeer**
- Agents message each other directly via internal event queue
- SchemaAgent publishes "schema_ready" event; RuleMapperAgent subscribes, etc.

#### 6.5 Ingest endpoint
`POST /api/v1/ingest`
- Input: `{ "supplier_batch_id": int, "version_id": int }`
- Selects orchestrator based on config
- Runs all 3 agents
- Returns job result: tables created, rules mapped count, rules persisted count

#### 6.6 Config endpoints
- `GET /api/v1/config` — current agent_type + communication_method
- `PUT /api/v1/config` — update settings

#### 6.7 Frontend updates (AI Powered Ingestion page)
- Config panel: dropdowns for agent type + communication method → PUT /api/v1/config
- Upload form: file + supplier_batch selection → triggers ingest flow
- Results panel: tables created, rules mapped, processing summary

---

## Phase 7: Gold Zone — Financial API

**Port**: 8006  
**Spec**: `design/api-specs/financial-api.yaml`

### Steps
1. Receive schema for `esu_financial_db` from project owner
2. Create SQLAlchemy models
3. Implement `POST /api/v1/publish` endpoint that normalizes and inserts clean records
4. Wire up Data Processor publish flow to call this endpoint

**Note**: This phase is currently blocked on receiving the financial DB schema. A stub endpoint is sufficient for earlier phases.

---

## Execution Order Summary

```
Phase 0: Setup          (Day 1)
Phase 1: File Manager   (Day 2-3)
Phase 2: Validation Svc (Day 3-4)
Phase 3: Transform Svc  (Day 4-5)
Phase 4: Data Processor (Day 5-7)
Phase 5: Frontend       (Day 6-9, overlaps with Phase 4)
Phase 6: Multi-Agent    (Day 9-12)
Phase 7: Financial API  (TBD — awaiting schema)
```

---

## Open Questions / Decisions Needed

| # | Question | Impact |
|---|---|---|
| 1 | What MySQL host/credentials should be used for local dev? | All services need `.env` config |
| 2 | Should file_store be a shared volume or per-service? | Affects Docker setup if containerized |
| 3 | Financial API DB schema? | Phase 7 blocked without it |
| 4 | Which Ollama model to use for local agent inference? | Multi-Agent Module config |
| 5 | Should the quarantine correction maintain a chain (multiple re-upload cycles)? | Already handled via `new_quarantine_reference` field, confirm expected behavior |
| 6 | Max file size limit for uploads? | File Manager config |
| 7 | Should multiple countries map to the same supplier, or is supplier always country-specific? | Supplier rule association design |
