# Data Ingestion Guide

**ESU Adaptive Multi-Agent Financial Data Pipeline**

This guide explains how data moves from a raw supplier file all the way to the clean financial database — in plain language — and how the AI agents assist in automating that process.

---

## Table of Contents

1. [The Big Picture](#1-the-big-picture)
2. [Standard Data Ingestion Workflow](#2-standard-data-ingestion-workflow)
   - [Step 1 — Upload the File (Bronze Zone)](#step-1--upload-the-file-bronze-zone)
   - [Step 2 — Process the Data (Silver Zone)](#step-2--process-the-data-silver-zone)
   - [Step 3 — Handle Quarantines](#step-3--handle-quarantines)
   - [Step 4 — Publish to Gold Zone](#step-4--publish-to-gold-zone)
3. [AI-Powered Ingestion Workflow](#3-ai-powered-ingestion-workflow)
4. [AI Agents — Who Does What](#4-ai-agents--who-does-what)
5. [AI Models Used](#5-ai-models-used)
6. [Agent Communication Patterns](#6-agent-communication-patterns)
   - [Pipeline](#pattern-1-pipeline-default)
   - [Centralized Planner](#pattern-2-centralized-planner)
   - [Peer-to-Peer](#pattern-3-peer-to-peer)
7. [End-to-End Summary](#7-end-to-end-summary)

---

## 1. The Big Picture

Data flows through three zones:

```
┌─────────────────────────────────────────────────────────────────────┐
│                         REACT UI  (port 3000)                       │
└──────────────────────────────┬──────────────────────────────────────┘
                               │  User actions
          ┌────────────────────┼────────────────────┐
          ▼                    ▼                    ▼
┌─────────────────┐  ┌──────────────────┐  ┌──────────────────┐
│   BRONZE ZONE   │  │   SILVER ZONE    │  │   GOLD ZONE      │
│                 │  │                  │  │                  │
│ File Manager    │  │ Validation Svc   │  │ Financial API    │
│ :8001           │  │ :8002            │  │ :8006            │
│                 │  │                  │  │                  │
│ • Accepts raw   │  │ Transformation   │  │ • Stores clean   │
│   files (CSV,   │  │ Svc :8003        │  │   normalized     │
│   XLSX, XML,    │  │                  │  │   financial      │
│   PDF, JPEG)    │  │ Data Processor   │  │   records        │
│                 │  │ :8004 (main      │  │                  │
│ • Converts      │  │  orchestrator)   │  │ • Used for       │
│   everything    │  │                  │  │   reporting &    │
│   to CSV        │  │ Multi-Agent AI   │  │   analysis       │
│                 │  │ :8005 (optional) │  │                  │
└─────────────────┘  └──────────────────┘  └──────────────────┘
```

**Simple rule:** Raw messy files go in on the left. Clean structured financial data comes out on the right.

---

## 2. Standard Data Ingestion Workflow

### Step 1 — Upload the File (Bronze Zone)

```
User selects supplier + batch
            │
            ▼
   Upload file via UI
   (CSV / XLSX / XML / PDF / JPEG)
            │
            ▼
   File Manager API (:8001)
   ┌─────────────────────────────────┐
   │  1. Save original file          │
   │  2. Detect file type            │
   │  3. Read content:               │
   │     • CSV   → read directly     │
   │     • XLSX  → extract sheet 1   │
   │     • XML   → flatten to rows   │
   │     • PDF   → extract text      │
   │     • JPEG  → OCR (tesseract)   │
   │  4. Convert to pandas DataFrame │
   │  5. Normalize column headers    │
   │     (lowercase + underscores)   │
   │  6. Save as converted.csv       │
   │  7. Record paths in DB          │
   └─────────────────────────────────┘
            │
            ▼
   File is now stored as a clean CSV
   ready for processing
```

**Result:** Whatever format the supplier sends — the system turns it into a consistent CSV with lowercase column names like `revenue`, `net_income`, `fiscal_year`.

---

### Step 2 — Process the Data (Silver Zone)

This is the main quality-control step. The Data Processor (:8004) orchestrates everything.

```
Data Processor reads the CSV from File Manager
            │
            ▼
   ┌─────────────────────────────────┐
   │  Create supplier tables (once)  │
   │  • <supplier>_raw_data          │
   │  • <supplier>_clean_data        │
   │  • <supplier>_quarantine_data   │
   │  • <supplier>_error_data        │
   └─────────────────────────────────┘
            │
            ▼
   Load every row into raw_data table
            │
            ▼
   ┌─────────────────────────────────────────────────────────┐
   │  For each row, apply rules in order (by index_number):  │
   │                                                         │
   │  ① Transformation rules (via :8003)                     │
   │    → clean/standardize the values                       │
   │    → e.g. trim whitespace, convert units, parse dates   │
   │                                                         │
   │  ② Validation rules (via :8002)                         │
   │    → check if values are acceptable                     │
   │    → e.g. not null, is a number, within valid range     │
   └─────────────────────────────────────────────────────────┘
            │
            ├─── All rules PASS ──────────► clean_data table
            │                               (status = READY)
            │
            └─── Any rule FAILS ──────────► quarantine_data table
                                            (status = PENDING)
```

**Result:** Each row is either "clean" (ready to publish) or "quarantine" (needs attention).

---

### Step 3 — Handle Quarantines

Quarantined rows have data issues. The user gets three choices per row:

```
Quarantine records found
            │
            ▼
   User downloads quarantine CSV
            │
            ▼
   ┌──────────────────────────────────────────────┐
   │  For each quarantined row, the user can:     │
   │                                              │
   │  Option A: FIX the data values               │
   │    → correct the wrong value in the CSV      │
   │    → row goes back through validation        │
   │                                              │
   │  Option B: BYPASS (bypass=true)              │
   │    → accept the row as-is without            │
   │      re-running validation rules             │
   │                                              │
   │  Option C: DISCARD (discard=true)            │
   │    → drop the row completely                 │
   └──────────────────────────────────────────────┘
            │
            ▼
   Re-upload corrected CSV
   (version number increments: v1 → v2 → v3...)
            │
            ▼
   Accepted rows move to clean_data
   Discarded rows stay in quarantine as DISCARD
```

---

### Step 4 — Publish to Gold Zone

```
User clicks "Publish" for a batch
            │
            ▼
   Data Processor reads all READY rows
   from <supplier>_clean_data
            │
            ▼
   ┌─────────────────────────────────────────┐
   │  Apply field mapping                    │
   │  • Map supplier field names →           │
   │    standard Gold Zone field names       │
   │  • e.g. "net_profit" → "net_income"     │
   │  • Apply unit multipliers               │
   │    (e.g. × 1000 if data is in thousands)│
   └─────────────────────────────────────────┘
            │
            ▼
   Send records to Financial API (:8006)
   in batches of 500 rows
            │
            ▼
   Financial API stores records in:
   • income_statement
   • balance_sheet
   • cash_flow_statement
   • financial_metrics
   • reporting_periods
   • companies
            │
            ▼
   Records marked as PUBLISHED in clean_data
```

**Result:** Clean, normalized financial data is now in the Gold Zone database, ready for reporting and analysis.

---

## 3. AI-Powered Ingestion Workflow

This is the **optional AI path** — instead of manually defining rules, the AI agents analyse the file and set everything up automatically.

```
User uploads a file in "AI Ingestion" section
            │
            ▼
   User selects:
   • LLM backend (Claude / Ollama / Groq)
   • Communication pattern (Pipeline / Centralized Planner / Peer-to-Peer)
            │
            ▼
   Multi-Agent Module (:8005) takes over
            │
            ▼
   ┌─────────────────────────────────────────────────────────────────┐
   │                    AI AGENT PIPELINE                            │
   │                                                                 │
   │  ┌──────────────┐    ┌────────────────┐    ┌────────────────┐  │
   │  │ Schema Agent │ →  │ Rule Mapper    │ →  │ Rule Writer    │  │
   │  │              │    │ Agent          │    │ Agent          │  │
   │  │ Reads CSV    │    │                │    │                │  │
   │  │ headers &    │    │ Looks at the   │    │ Writes Python  │  │
   │  │ sample rows  │    │ schema and all │    │ code for any   │  │
   │  │              │    │ existing rules │    │ rules that     │  │
   │  │ Outputs:     │    │                │    │ don't exist    │  │
   │  │ column names,│    │ Outputs:       │    │ yet            │  │
   │  │ data types,  │    │ which rules    │    │                │  │
   │  │ sample values│    │ apply to which │    │ Outputs:       │  │
   │  │              │    │ fields         │    │ .py files      │  │
   │  └──────────────┘    └────────────────┘    └────────────────┘  │
   └─────────────────────────────────────────────────────────────────┘
            │
            ▼
   Rule associations saved to database
   (supplier_rule_association + supplier_rule_params)
            │
            ▼
   Standard processing continues as normal
   (Step 2 → Step 3 → Step 4 above)
```

**The key benefit:** For a brand-new supplier with unknown fields, you don't need to manually decide which validation rules apply to which columns — the AI reads the file and figures it out.

---

## 4. AI Agents — Who Does What

### Schema Agent

| Item | Detail |
|---|---|
| **What it does** | Reads the first 10 rows of the uploaded CSV and asks the LLM to analyse the structure |
| **Input** | CSV sample (10 rows as text) |
| **Output** | JSON with column names, inferred data types (`string`, `integer`, `float`, `date`, `boolean`), sample values, and whether each column is nullable |
| **Why it's needed** | The pipeline needs to know what kind of data each column holds before it can apply the right rules |

**Example output:**
```json
{
  "columns": [
    {"name": "revenue", "inferred_type": "float", "sample_values": ["1200000", "980000"], "nullable": false},
    {"name": "fiscal_year", "inferred_type": "integer", "sample_values": ["2022", "2023"], "nullable": false}
  ]
}
```

---

### Rule Mapper Agent

| Item | Detail |
|---|---|
| **What it does** | Looks at the schema from Schema Agent + all existing validation and transformation rules, then decides which rules should apply to which columns |
| **Input** | Schema JSON + list of all available rules from Validation Service (:8002) + Transformation Service (:8003) |
| **Output** | Ordered list of rule-to-field assignments with execution index numbers |
| **Why it's needed** | Manually associating 20+ rules to 30+ columns per supplier is tedious — the LLM does it in seconds |

**Example output:**
```json
{
  "rule_mappings": [
    {"index": 1, "type": "VALIDATE", "rule_key": "not_null_check", "input_fields": ["revenue"], "reason": "revenue must always be present"},
    {"index": 2, "type": "TRANSFORM", "rule_key": "trim_whitespace", "input_fields": ["company_name"], "output_fields": ["company_name"], "reason": "remove accidental spaces"}
  ]
}
```

---

### Rule Writer Agent

| Item | Detail |
|---|---|
| **What it does** | For any rule the Rule Mapper recommends that doesn't exist yet, it writes a complete Python script for it |
| **Input** | Rule name, type (VALIDATE or TRANSFORM), description, input/output field names |
| **Output** | A Python `.py` file with a `process(*args)` function |
| **Why it's needed** | New suppliers sometimes need new rules that weren't anticipated — instead of manually writing Python, the LLM generates it |

**Example generated validation script:**
```python
def process(*args):
    value = args[0]
    try:
        if float(value) < 0:
            return {"valid": False, "description": "Revenue cannot be negative"}
        return {"valid": True, "description": "OK"}
    except (TypeError, ValueError):
        return {"valid": False, "description": "Revenue must be a number"}
```

---

## 5. AI Models Used

The system supports three LLM backends. You choose one via the `AGENT_TYPE` environment variable.

| Backend | Key | Default Model | How it connects |
|---|---|---|---|
| **Anthropic Claude** | `claude` | `claude-sonnet-4-6` | Cloud API via `CLAUDE_API_KEY` |
| **Ollama** | `ollama` | `llama3.2` (configurable) | Local inference via `OLLAMA_BASE_URL` |
| **Groq** | `groq` | `llama-3.3-70b-versatile` | Cloud API via `GROQ_API_KEY` |

All three backends expose the same interface — **the agents don't know or care which model is running underneath.** This is the pluggable LLM design.

```
┌─────────────────────────────────────────────────────┐
│              Agent (e.g. SchemaAgent)               │
│                                                     │
│   llm.complete(system_prompt, user_message)         │
└──────────────────────────┬──────────────────────────┘
                           │
          ┌────────────────┼────────────────┐
          ▼                ▼                ▼
   ┌────────────┐  ┌─────────────┐  ┌────────────┐
   │  Claude    │  │   Ollama    │  │   Groq     │
   │  Client    │  │   Client    │  │   Client   │
   │            │  │             │  │            │
   │  Anthropic │  │  Local LLM  │  │  Groq API  │
   │  API       │  │  (llama3.2, │  │  (llama-   │
   │  (Claude   │  │  mistral,   │  │  3.3-70b)  │
   │  Sonnet)   │  │  etc.)      │  │            │
   └────────────┘  └─────────────┘  └────────────┘
```

**Which model to use?**

- **Claude Sonnet** — most accurate for structured JSON output; best for complex financial schemas
- **Groq (llama-3.3-70b)** — fast, cost-effective cloud option; good general-purpose performance
- **Ollama (llama3.2)** — fully offline / private; slower but no API costs or data leaving your machine

---

## 6. Agent Communication Patterns

Once you pick an LLM, you also choose how the three agents talk to each other. There are three patterns:

---

### Pattern 1: Pipeline (Default)

```
Schema Agent → output ──► Rule Mapper Agent → output ──► Rule Writer Agent
```

**How it works:** Each agent runs one after another. The output of one agent is passed directly as the input to the next. There is no coordination layer — just a simple chain.

```
┌──────────────────────────────────────────────────────────────────┐
│  PIPELINE ORCHESTRATOR                                           │
│                                                                  │
│  1. SchemaAgent.run(csv_sample)                                  │
│              │                                                   │
│              │ schema dict                                       │
│              ▼                                                   │
│  2. RuleMapperAgent.run(schema, rules, transforms)               │
│              │                                                   │
│              │ rule_mappings list                                │
│              ▼                                                   │
│  3. RuleWriterAgent.run(...)  ← only for missing rules           │
│              │                                                   │
│              │ generated Python code                             │
│              ▼                                                   │
│  4. Return combined result                                       │
└──────────────────────────────────────────────────────────────────┘
```

**Best for:** Predictable, straightforward ingestion where the steps never change.

---

### Pattern 2: Centralized Planner

```
                    ┌─────────────────────┐
                    │   PLANNER (LLM)     │
                    │                     │
                    │ Reads the task and  │
                    │ decides which agents│
                    │ to run and in what  │
                    │ order               │
                    └──────────┬──────────┘
                               │ execution plan
                    ┌──────────┴──────────┐
                    ▼                     ▼
          ┌──────────────┐     ┌──────────────────┐
          │ Schema Agent │     │ Rule Mapper Agent │
          └──────────────┘     └──────────────────┘
                                        │
                               ┌────────┴────────┐
                               ▼                 ▼
                      ┌─────────────┐   (skipped if no
                      │ Rule Writer │    new rules needed)
                      │ Agent       │
                      └─────────────┘
```

**How it works:** Before running any agents, the Planner LLM call decides the execution plan (which agents, in what order). Then the agents run according to that plan.

**Best for:** Complex or variable tasks where the steps might differ per supplier.

---

### Pattern 3: Peer-to-Peer

```
  ┌──────────────┐         ┌────────────────┐         ┌────────────────┐
  │ Schema Agent │         │ Rule Mapper    │         │ Rule Writer    │
  │              │         │ Agent          │         │ Agent          │
  │  Publishes:  │         │                │         │                │
  │  schema ─────┼────────►│ Reads schema   │         │                │
  │              │         │ from shared    │         │                │
  │              │         │ state          │         │                │
  │              │         │                │         │                │
  │              │         │ Publishes:     │         │                │
  │              │         │ rule_mappings ─┼────────►│ Reads mappings │
  │              │         │                │         │ from shared    │
  │              │         │                │         │ state          │
  └──────────────┘         └────────────────┘         └────────────────┘
                                    ▲
                           Shared State (dict)
                           agents read/write here
```

**How it works:** Agents communicate through a shared in-memory state dictionary (a "message board"). Each agent publishes its output to the shared state, and the next agent reads from it directly. There is no central coordinator.

**Best for:** Demonstrating decentralized agent coordination; flexible if agents need to check each other's outputs mid-run.

---

### Comparison Table

| Feature | Pipeline | Centralized Planner | Peer-to-Peer |
|---|---|---|---|
| Who decides the order? | Hardcoded in code | Planner LLM call | Each agent decides for itself |
| LLM calls per run | 3 (one per agent) | 4 (planner + 3 agents) | 3 (one per agent) |
| Can skip steps? | No | Yes (planner may omit agents) | No |
| Communication method | Direct function calls | Planner dispatches agents | Shared state dictionary |
| Best for | Simple, predictable runs | Dynamic / variable workflows | Decentralized coordination |

---

## 7. End-to-End Summary

```
┌─────────────────────────────────────────────────────────────────────────┐
│                     COMPLETE DATA JOURNEY                               │
│                                                                         │
│  SUPPLIER FILE                                                          │
│  (CSV/XLSX/XML/PDF/JPEG)                                                │
│       │                                                                 │
│       ▼                                                                 │
│  ① BRONZE ZONE — File Manager (:8001)                                   │
│     • Detect file type                                                  │
│     • Convert to CSV                                                    │
│     • Normalize column names                                            │
│       │                                                                 │
│       ▼                                                                 │
│  ② SILVER ZONE — Data Processor (:8004) orchestrates:                   │
│     • Load raw rows into database                                       │
│     • Apply transformation rules (via :8003) → clean values            │
│     • Apply validation rules (via :8002) → pass/fail each row          │
│     • Route rows: PASS → clean_data | FAIL → quarantine_data           │
│       │                                                                 │
│       ▼                                                                 │
│  ③ QUARANTINE RESOLUTION (if needed)                                    │
│     • User reviews quarantine rows                                      │
│     • Fix values / bypass / discard                                     │
│     • Re-upload corrected file                                          │
│       │                                                                 │
│       ▼                                                                 │
│  ④ GOLD ZONE — Financial API (:8006)                                    │
│     • Map supplier fields → standard financial fields                   │
│     • Apply unit multipliers                                            │
│     • Store in normalized financial tables                              │
│                                                                         │
│  ─────────────── OPTIONAL AI PATH ───────────────                       │
│                                                                         │
│  ⓪ BEFORE Step ② (replaces manual rule setup):                         │
│     Multi-Agent Module (:8005) with chosen LLM:                        │
│     • Schema Agent   → reads CSV structure                              │
│     • Rule Mapper    → assigns rules to fields automatically            │
│     • Rule Writer    → generates Python rule scripts if needed          │
│     Then Steps ①-④ above run as normal                                  │
└─────────────────────────────────────────────────────────────────────────┘
```

### Record Status Lifecycle

```
Uploaded CSV row
      │
      ▼
   RAW  (just loaded)
      │
      ├─ passes all rules ──► READY (in clean_data)
      │                           │
      │                           └─ published ──► PUBLISHED
      │
      └─ fails a rule ──────► PENDING (in quarantine_data)
                                  │
                                  ├─ fixed & re-validated ──► moves to clean_data (READY)
                                  ├─ bypass ─────────────────► moves to clean_data (READY)
                                  └─ discard ────────────────► stays as DISCARD
```

---

*For setup instructions, see [README.md](README.md). For implementation details, see [IMPLEMENTATION_PLAN.md](IMPLEMENTATION_PLAN.md).*
