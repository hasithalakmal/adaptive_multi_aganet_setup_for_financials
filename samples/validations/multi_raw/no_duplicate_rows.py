"""
MULTI_RAW validation — no_duplicate_rows
Operates on the entire DataFrame. Fails if any two rows are completely identical
across all columns (excluding the system-added id/status columns).

Input param (index 0):  dataframe_input  (DATA_FRAME)  — the full pandas DataFrame

Returns: { "valid": bool, "description": str }

Note: The process engine passes a pandas DataFrame object for MULTI_RAW rules.
"""
import pandas as pd


# Columns injected by the pipeline — excluded from duplicate check
_SYSTEM_COLS = {"id", "raw_data_refferance", "supplier_batch_id", "version_id", "status",
                "clean_data_refferance", "new_quarantine_refferance", "discard", "bypass"}


def process(*args):
    df = args[0]

    if not isinstance(df, pd.DataFrame):
        return {"valid": False, "description": "Expected a DataFrame as input."}

    if df.empty:
        return {"valid": True, "description": "DataFrame is empty — no duplicates."}

    # Only compare business columns, not pipeline-injected system columns
    business_cols = [c for c in df.columns if c.lower() not in _SYSTEM_COLS]
    if not business_cols:
        return {"valid": True, "description": "No business columns to compare."}

    subset = df[business_cols]
    duplicated_mask = subset.duplicated(keep=False)
    dup_count = duplicated_mask.sum()

    if dup_count == 0:
        return {
            "valid": True,
            "description": f"No duplicate rows found across {len(df)} records.",
        }

    dup_indices = df.index[duplicated_mask].tolist()
    return {
        "valid": False,
        "description": (
            f"{dup_count} duplicate row(s) detected (row indices: {dup_indices[:10]}"
            f"{'...' if len(dup_indices) > 10 else ''}). "
            "Each row must be unique."
        ),
    }
