import re

def process(*args):
    name = args[0] if args else ''
    pattern = r"^snapshotdb_gcc_financial_data_\d{4}$"
    if re.match(pattern, name):
        return {"valid": True, "description": "Name matches expected pattern."}
    return {"valid": False, "description": f"'{name}' does not match pattern {pattern}."}