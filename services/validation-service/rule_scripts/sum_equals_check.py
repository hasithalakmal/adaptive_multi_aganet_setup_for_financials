def process(*args):
    """Checks that field_a + field_b == field_c (within a small floating-point tolerance)."""
    try:
        a = float(str(args[0]).replace(",", ""))
        b = float(str(args[1]).replace(",", ""))
        c = float(str(args[2]).replace(",", ""))
    except (ValueError, TypeError) as e:
        return {"valid": False, "description": f"Non-numeric input: {e}"}
    tolerance = 0.01
    if abs((a + b) - c) > tolerance:
        return {"valid": False, "description": f"{a} + {b} = {a + b}, but expected {c} (tolerance ±{tolerance})"}
    return {"valid": True, "description": "OK"}
