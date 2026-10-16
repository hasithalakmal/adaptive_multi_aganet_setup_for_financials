def process(shares):
    try:
        n = float(shares)
        ok = n > 0
        return {"valid": ok, "description": "Shares outstanding is positive." if ok else "Shares outstanding must be positive."}
    except Exception:
        return {"valid": False, "description": "Shares outstanding is not a number."}