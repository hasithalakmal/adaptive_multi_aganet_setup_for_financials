def process(*args):
    """Checks that field_a / field_b == expected_ratio (within 1% tolerance)."""
    try:
        a = float(str(args[0]).replace(",", ""))
        b = float(str(args[1]).replace(",", ""))
        expected = float(str(args[2]).replace(",", ""))
    except (ValueError, TypeError) as e:
        return {"valid": False, "description": f"Non-numeric input: {e}"}
    if b == 0:
        return {"valid": False, "description": "Denominator (field_b) is zero"}
    actual = a / b
    tolerance = abs(expected) * 0.01  # 1% relative tolerance
    if abs(actual - expected) > max(tolerance, 0.0001):
        return {"valid": False, "description": f"{a} / {b} = {actual:.4f}, expected ratio {expected:.4f}"}
    return {"valid": True, "description": "OK"}
