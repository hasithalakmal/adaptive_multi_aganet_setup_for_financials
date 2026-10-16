def process(*args):
    rev, opinc, om = args
    if rev == 0:
        return {"valid": False, "description": "Revenue is zero; cannot compute margin"}
    expected = opinc / rev * 100
    valid = abs(om - expected) <= 0.01
    desc = f"Operating margin {om} vs expected {expected:.4f} from opinc/rev"
    return {"valid": valid, "description": desc}