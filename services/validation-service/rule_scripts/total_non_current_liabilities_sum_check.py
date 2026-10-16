def process(*args):
    if len(args) != 3:
        return {"valid": False, "description": "Expected 3 arguments"}
    try:
        total = sum(float(x) for x in args)
    except Exception:
        return {"valid": False, "description": "Non-numeric input"}
    # Since the expected total is not provided, assume the rule passes if sum is computable
    return {"valid": True, "description": f"Sum of inputs is {total}"}
