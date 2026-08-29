def process(*args):
    assets = args[0]
    liabilities = args[1]
    equity = args[2]
    _null_like = {"", "nan", "NaN", "null", "Null", "NULL", "None"}
    if any(v is None or str(v).strip() in _null_like for v in (assets, liabilities, equity)):
        return {"valid": True, "description": "Skipped (one or more null values)"}
    try:
        a = float(assets)
        l = float(liabilities)
        e = float(equity)
    except (ValueError, TypeError):
        return {"valid": False, "description": "One or more values are not numeric"}
    if a == 0:
        return {"valid": False, "description": "Total assets is zero; cannot perform balance sheet check"}
    imbalance_ratio = abs(a - l - e) / abs(a)
    if imbalance_ratio > 0.05:
        return {
            "valid": False,
            "description": (
                f"Balance sheet imbalance: assets({a}) != liabilities({l}) + equity({e}); "
                f"ratio={imbalance_ratio:.4f} > 0.05"
            ),
        }
    return {"valid": True, "description": "OK"}
