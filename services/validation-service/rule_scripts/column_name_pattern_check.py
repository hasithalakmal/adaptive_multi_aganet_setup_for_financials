import re

def process(*args):
    name = args[0] if args else ''
    pattern = r'^snapshotdb_gcc_\w+_\d{4}$'
    if re.match(pattern, name):
        return {"valid": True, "description": "Column name matches required pattern."}
    return {"valid": False, "description": f'Invalid column name "{name}". Expected pattern: snapshotdb_gcc_<name>_YYYY.'}