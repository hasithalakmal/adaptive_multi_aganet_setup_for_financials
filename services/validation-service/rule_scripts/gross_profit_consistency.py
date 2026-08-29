def process(*args):
    revenue = args[0]
    cogs = args[1]
    gross_profit = args[2]
    _null_like = {"", "nan", "NaN", "null", "Null", "NULL", "None"}
    if any(v is None or str(v).strip() in _null_like for v in (revenue, cogs, gross_profit)):
        return {"valid": True, "description": "Skipped (one or more null values)"}
    try:
        rev = float(revenue)
        c = float(cogs)
        gp = float(gross_profit)
    except (ValueError, TypeError):
        return {"valid": False, "description": "One or more values are not numeric"}
    expected_gp = rev - c
    tolerance = 0.01 * abs(gp) if gp != 0 else 0.01
    if abs(expected_gp - gp) > tolerance:
        return {
            "valid": False,
            "description": (
                f"Gross profit inconsistency: revenue({rev}) - cogs({c}) = {expected_gp:.4f}, "
                f"but gross_profit = {gp:.4f} (diff={abs(expected_gp - gp):.4f} > tolerance={tolerance:.4f})"
            ),
        }
    return {"valid": True, "description": "OK"}
