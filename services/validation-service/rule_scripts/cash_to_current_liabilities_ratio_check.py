def process(*args):
    try:
        cash, cl = args
        ratio = cash / cl if cl else float('inf')
        valid = 0 <= ratio <= 2.0
        return {"valid": valid, "description": f"Ratio={ratio:.2f}, expected 0‑2.0"}
    except Exception as e:
        return {"valid": False, "description": str(e)}