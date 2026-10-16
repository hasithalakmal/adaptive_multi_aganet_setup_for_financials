import re

def process(*args):
    if not args: return {"valid": False, "description": "Missing industry_classification"}
    val = str(args[0]).strip() if args[0] is not None else ""
    if not val: return {"valid": False, "description": "Empty industry classification"}
    if re.fullmatch(r"[A-Z]{2,3}-[A-Z0-9]{2,4}", val): return {"valid": True, "description": "Valid industry code format (XX-XXXX)"}
    if len(val) <= 50 and re.fullmatch(r"[A-Za-z0-9 \-&/()]+", val): return {"valid": True, "description": "Valid industry name"}
    return {"valid": False, "description": "Invalid industry code or name format"}