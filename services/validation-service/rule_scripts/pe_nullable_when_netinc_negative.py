def process(netinc, pe):
    if netinc is None or (isinstance(netinc, str) and not netinc):
        return {"valid": False, "description": "netinc is null or empty"}
    if not isinstance(netinc, (int, float)):
        try:
            netinc = float(netinc)
        except (ValueError, TypeError):
            return {"valid": False, "description": "netinc is not numeric"}
    if netinc < 0:
        if pe is not None:
            return {"valid": False, "description": "P/E should be NULL when net income is negative"}
        return {"valid": True, "description": "P/E is NULL as expected for negative net income"}
    if pe is None or not isinstance(pe, (int, float)):
        try:
            pe = float(pe)
        except (ValueError, TypeError):
            return {"valid": False, "description": "P/E is not numeric needed for positive net income"}
        return {"valid": False, "description": "P/E should be provided for positive net income"}
    if pe <= 0:
        return {"valid": False, "description": "P/E must be positive when net income is positive"}
    return {"valid": True, "description": "P/E is positive for positive net income"}