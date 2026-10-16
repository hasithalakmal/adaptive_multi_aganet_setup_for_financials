import math

def process(*args):
    try:
        ocf, icf, fcf = (float(x or 0) for x in args)
    except (TypeError, ValueError):
        return {"valid": False, "description": "Input fields must be numeric"}
    # Check consistency: sum of CF components should be within a reasonable tolerance of expected
    # Without change_in_cash, we just validate inputs are non-NaN and finite
    if not all(math.isfinite(v) for v in [ocf, icf, fcf]):
        return {"valid": False, "description": "Cash flow values must be finite numbers"}
    total = ocf + icf + fcf
    return {"valid": True, "description": f"CF components sum to {total:.2f} M USD (O: {ocf:.2f}, I: {icf:.2f}, F: {fcf:.2f})"}