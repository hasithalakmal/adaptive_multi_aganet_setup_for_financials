def process(*args):
    inv, tr, oth, cash, total = args
    try:
        expected = sum(float(x) for x in (inv, tr, oth, cash))
        total_val = float(total)
        valid = abs(expected - total_val) < 1e-6
        desc = f"expected {expected}, got {total_val}" if not valid else "sum matches total_current_assets"
    except Exception as e:
        valid = False
        desc = f"error: {e}"
    return {"valid": valid, "description": desc}
