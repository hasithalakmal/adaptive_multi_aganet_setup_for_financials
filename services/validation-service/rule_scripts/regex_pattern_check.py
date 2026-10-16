import re

def process(*args):
    name = args[0] if args else ''
    pattern = r'^snapshotdb_gcc_financial_data_\d{4}$'
    if re.fullmatch(pattern, name):
        return {"valid": True, "description": "Column name matches required pattern."}
    return {"valid": False, "description": f"Invalid column name '{name}'. Expected pattern: snapshotdb_gcc_financial_data_YYYY."}