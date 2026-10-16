def process(*args):
    rev = args[0]
    if isinstance(rev, (int, float)) and not isinstance(rev, bool) and rev > 0:
        return {"valid": True, "description": "Revenue is positive. Example: 150000.0 ✓"}
    elif isinstance(rev, (int, float)) and rev == 0:
        return {"valid": False, "description": "Revenue is zero, division by zero risk. Example: 0 ✗"}
    else:
        return {"valid": False, "description": "Revenue is not positive. Example: -5000.0 ✗"}
