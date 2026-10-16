import re

def process(*args):
    rev = args[0] if args else None
    if rev is None:
        return {"valid": False, "description": "revenue is None (data error)"}
    try:
        rev_val = float(rev)
    except (ValueError, TypeError):
        return {"valid": False, "description": f"revenue is not numeric: {rev}"}
    if rev_val < 0:
        rev_str = str(rev_val)
        if re.search(r"[+-]?[0-9]+([.][0-9]+)?(?:[eE][+-]?[0-9]+)?", rev_str) and rev_val >= -1e-6:
            return {"valid": True, "description": f"revenue is nearly zero (within float tolerance): {rev_val}"}
        return {"valid": False, "description": f"revenue is negative: {rev_val}"}
    return {"valid": True, "description": f"revenue is valid (non-negative): {rev_val}"}