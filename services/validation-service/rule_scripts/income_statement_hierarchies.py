def process(rev, grossp, opinc, ebitda, netinc):
    try:
        rev, gp, oi, ebitda, ni = float(rev), float(grossp), float(opinc), float(ebitda), float(netinc)
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid numeric input"}
    conditions = [
        (rev >= gp, "Revenue >= Gross Profit"),
        (gp >= oi, "Gross Profit >= Operating Income"),
        (oi >= ebitda, "Operating Income >= EBITDA"),
        (ebitda >= ni, "EBITDA >= Net Income")
    ]
    failures = [desc for cond, desc in conditions if not cond]
    if failures:
        return {"valid": False, "description": "; ".join(failures)}
    return {"valid": True, "description": "All hierarchy checks passed"}