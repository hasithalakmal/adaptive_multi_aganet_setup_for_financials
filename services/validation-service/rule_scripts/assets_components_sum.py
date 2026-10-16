def process(*args):
    total, intangible, tangible, current = args
    try:
        expected = float(intangible) + float(tangible) + float(current)
        actual = float(total)
        valid = abs(actual - expected) < 1e-6
    except Exception:
        valid = False
    desc = "Total assets match sum of components" if valid else "Total assets do not equal sum of intangible, tangible and current assets"
    return {"valid": valid, "description": desc}