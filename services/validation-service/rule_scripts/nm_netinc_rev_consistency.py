def process(nm, netinc, rev):
    try:
        threshold = 1.0
        if any(v is None for v in (nm, netinc, rev)) or rev == 0:
            return {"valid": False, "description": "Missing values or zero revenue"}
        expected = (netinc / rev) * 100
        diff = abs(nm - expected)
        if diff > threshold:
            return {"valid": False, "description": f"Net margin mismatch: {nm} vs expected {expected:.2f} (diff={diff:.2f})"}
        return {"valid": True, "description": "Net margin consistent with netinc/rev*100"}
    except Exception as e:
        return {"valid": False, "description": f"Validation error: {e}"}