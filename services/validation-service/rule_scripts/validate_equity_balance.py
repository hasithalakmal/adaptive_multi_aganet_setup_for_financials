def process(*args):
    ta, tl, te = args
    if ta is None or tl is None:
        return {"valid": False, "description": "Missing total_assets or total_liabilities"}
    try:
        implied = float(ta) - float(tl)
        if te is not None:
            eq = abs(implied - float(te)) < 1e-6
            return {"valid": eq, "description": f"Total equity matches (TA={ta}, TL={tl}, TE={te})" if eq else f"MISMATCH: TA-TL={implied:.4f} vs TE={te}"}
        return {"valid": False, "description": "total_equity is required"}
    except (TypeError, ValueError):
        return {"valid": False, "description": "Non-numeric input"}