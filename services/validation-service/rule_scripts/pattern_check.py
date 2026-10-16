import re

def process(*args):
    if not args:
        return {"valid": False, "description": "No input provided"}
    val = str(args[0])
    pattern = r"^snapshotdb_gcc_financial_data_\d{4}$"
    if re.fullmatch(pattern, val):
        return {"valid": True, "description": "Matches snapshot naming pattern"}
    return {"valid": False, "description": f"'{val}' does not match pattern snapshotdb_gcc_financial_data_YYYY"}