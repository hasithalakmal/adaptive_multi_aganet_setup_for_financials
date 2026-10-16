"""Validate total_non_current_liabilities against the sum of its components."""

def process(*args):
    ltb, dtl, onc, total = args
    # Handle NaN / None
    for v in (ltb, dtl, onc, total):
        if v is None or (hasattr(v, 'isna') and v.isna()):
            return {"valid": True, "description": "Skipped validation: missing value detected"}
    try:
        expected = float(ltb) + float(dtl) + float(onc)
    except (TypeError, ValueError):
        return {"valid": False, "description": "Input values could not be interpreted as numbers"}
    actual = float(total)
    tolerance = 0.01
    ok = abs(expected - actual) <= tolerance
    return {
        "valid": ok,
        "description": (
            f"Sum of components = {expected:.4f}, reported total = {actual:.4f}"
            if not ok else None or f"Total {actual:.4f} matches sum {expected:.4f} (within {tolerance})"
        ),
    }