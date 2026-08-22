# Sample Rules & Test Data

This directory contains ready-to-upload Python scripts for all rule types,
plus a sample CSV to drive end-to-end testing.

---

## Directory Layout

```
samples/
├── data/
│   └── supplier_invoices.csv        ← upload this in Ingest Data → Upload File
├── validations/
│   ├── single_field/
│   │   ├── phone_format_check.py
│   │   └── integer_check.py
│   ├── multi_field/
│   │   ├── max_value_check.py
│   │   └── conditional_required_check.py
│   └── multi_raw/
│       └── no_duplicate_rows.py
└── transformations/
    ├── single_field/
    │   ├── title_case.py
    │   └── remove_spaces.py
    └── multi_field/
        └── calculate_percentage.py
```

---

## Validation Rules

Upload these through **Rule Management → Add Validation**.

### SINGLE_FIELD

| File | Rule Key | Description | Input Param (index 0) |
|---|---|---|---|
| `single_field/phone_format_check.py` | `phone_format_check` | Validates phone numbers (digits, +, spaces, dashes, dots, parentheses, 7–20 chars) | `text_value` / TEXT |
| `single_field/integer_check.py` | `integer_check` | Fails if value has a fractional part (e.g. 3.14 fails, 42 passes) | `text_value` / TEXT |

**UI steps:**
1. Rule Key: e.g. `phone_format_check`
2. Type: `SINGLE_FIELD`
3. Input Parameters → Name: `text_value`, Data Type: `TEXT`, Required: ✓
4. Upload the `.py` file

---

### MULTI_FIELD

| File | Rule Key | Description | Params (in order) |
|---|---|---|---|
| `multi_field/max_value_check.py` | `max_value_check` | Value must not exceed a specified maximum | index 0: `decimal_value` / DECIMAL · index 1: `decimal_max` / DECIMAL |
| `multi_field/conditional_required_check.py` | `conditional_required_check` | If Field A is non-empty, Field B must also be non-empty | index 0: `text_field_a` / TEXT · index 1: `text_field_b` / TEXT |

**UI steps:**
1. Type: `MULTI_FIELD`
2. Add input params in order (use the + Add param button)

---

### MULTI_RAW

| File | Rule Key | Description | Input Param (index 0) |
|---|---|---|---|
| `multi_raw/no_duplicate_rows.py` | `no_duplicate_rows` | Scans the entire DataFrame and fails if any two rows are completely identical | `dataframe_input` / DATA_FRAME |

**UI steps:**
1. Type: `MULTI_RAW`
2. Input param is auto-set to `DATA_FRAME` — just give it a name like `dataframe_input`

---

## Transformation Rules

Upload these through **Rule Management → Add Transformation**.

### SINGLE_FIELD

| File | Transformation Key | Description | Input | Output |
|---|---|---|---|---|
| `single_field/title_case.py` | `title_case` | Converts string to Title Case (`john smith` → `John Smith`) | `text_input` / TEXT | `text_output` / TEXT |
| `single_field/remove_spaces.py` | `remove_spaces` | Removes all spaces from a string (`INV 001` → `INV001`) | `text_input` / TEXT | `text_output` / TEXT |

**UI steps:**
1. Type: `SINGLE_FIELD`
2. Input Parameters: 1 row — Name: `text_input`, Type: TEXT
3. Output Parameters: 1 row — Name: `text_output`, Type: TEXT

---

### MULTI_FIELD

| File | Transformation Key | Description | Inputs | Output |
|---|---|---|---|---|
| `multi_field/calculate_percentage.py` | `calculate_percentage` | Computes `(numerator / denominator) × 100` rounded to 2dp | index 0: `decimal_numerator` / DECIMAL · index 1: `decimal_denominator` / DECIMAL | `decimal_output` / DECIMAL |

**UI steps:**
1. Type: `MULTI_FIELD`
2. Input Parameters: 2 rows in order
3. Output Parameters: 1 row — Name: `decimal_output`, Type: DECIMAL

---

## Sample CSV — `data/supplier_invoices.csv`

Columns: `invoice_id`, `supplier_name`, `contact_email`, `phone`, `amount`,
`tax_amount`, `total_amount`, `invoice_date`, `status`

### Intentional test cases

| Row | Issue | Triggered rule |
|---|---|---|
| INV006 | Empty supplier_name, contact_email | `not_null_check` |
| INV006 | Invalid phone (`invalid-phone-!!!`) | `phone_format_check` |
| INV007 | Empty contact_email | `not_null_check`, `email_format_check` |
| INV008 | `amount + tax ≠ total` (400+40 ≠ 500) | `sum_equals_check` |
| INV009 | Negative amount and tax | `non_negative_check`, `positive_number_check` |
| INV011 | Exact duplicate of INV001 | `no_duplicate_rows` |
| INV014 | `invoice_date` = `not-a-date` | `date_format_check` |
| INV015 | `total_amount` may exceed max threshold | `max_value_check` |

### Suggested rule associations for this supplier

```
TRANSFORM  title_case            → supplier_name    (index 1)
TRANSFORM  trim                  → contact_email    (index 2)
VALIDATE   not_null_check        → invoice_id       (index 1)
VALIDATE   not_null_check        → supplier_name    (index 2)
VALIDATE   email_format_check    → contact_email    (index 3)
VALIDATE   phone_format_check    → phone            (index 4)
VALIDATE   positive_number_check → amount           (index 5)
VALIDATE   non_negative_check    → tax_amount       (index 6)
VALIDATE   sum_equals_check      → amount, tax_amount, total_amount  (index 7)
VALIDATE   date_format_check     → invoice_date     (index 8)
VALIDATE   no_duplicate_rows     → (full dataset)   (index 9)
```
