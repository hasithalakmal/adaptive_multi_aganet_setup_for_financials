import re

def process(*args):
    if not args:
        return {"valid": False, "description": "No input provided"}
    name = args[0]
    pattern = r"^snapshotdb_gcc_financial_data_\d{4}$"
    if re.match(pattern, name):
        return {"valid": True, "description": "Snapshot name matches expected pattern"}
    return {"valid": False, "description": f"'{name}' does not match pattern 'snapshotdb_gcc_financial_data_YYYY'"}