def process(*args):
    std = args[2]
    payables = args[0] if args[0] is not None else 0
    borrowings = args[1] if args[1] is not None else 0
    other = args[2] if args[2] is not None else 0
    calc = payables + borrowings + other
    tol = max(std, calc) * 0.01
    valid = abs(calc - std) <= tol
    return {"valid": valid, "description": f"Components sum {calc:.2f}, reported {std:.2f}" if not valid else "Sum matches"}
