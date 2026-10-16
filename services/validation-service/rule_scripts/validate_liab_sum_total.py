def process(*args):
    non_current = float(args[0])
    current = float(args[1])
    total = float(args[2])
    computed_total = non_current + current
    valid = abs(total - computed_total) <= 0.01
    return {"valid": valid, "description": f"Total liabilities verified: {non_current}+{current}={total}"}