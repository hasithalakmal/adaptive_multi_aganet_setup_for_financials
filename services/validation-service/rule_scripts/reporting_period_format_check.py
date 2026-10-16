import re

def process(*args):
    # Expect a single argument: reporting_period
    if len(args) != 1:
        return {"valid": False, "description": "Expected 1 argument"}
    rp = str(args[0]) if args[0] is not None else ""
    pattern = r'^(\d{4})-(0[1-9]|1[0-2])(-([0-2]\d|3[01]))?$'
    if re.fullmatch(pattern, rp):
        return {"valid": True, "description": "Valid reporting period format"}
    return {"valid": False, "description": "Invalid format, expected YYYY-MM or YYYY-MM-DD"}