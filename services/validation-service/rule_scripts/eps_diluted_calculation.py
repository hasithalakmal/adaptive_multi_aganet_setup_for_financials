def process(*args):
    ni, sh, eps = args
    if ni is None or sh is None or eps is None or sh == 0:
        return {"valid": False, "description": "Missing or zero shares"}
    expected = ni / sh
    if abs(eps - expected) > 0.01 * abs(expected):
        return {"valid": False, "description": f"EPS mismatch: expected {expected:.2f}, got {eps:.2f}"}
    return {"valid": True, "description": "Diluted EPS matches Net Income / Diluted Shares"}