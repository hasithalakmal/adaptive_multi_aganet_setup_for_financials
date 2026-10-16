def process(gross_earnings, selling_general_admin, profit_before_interest_tax):
    try:
        ge, sga, pbit = float(gross_earnings), float(selling_general_admin), float(profit_before_interest_tax)
    except (TypeError, ValueError):
        return {"valid": False, "description": "Invalid numeric input"}
    expected = abs(ge - sga - pbit)
    if ge > 0:
        ratio = expected / ge
    else:
        ratio = 0.0 if expected == 0 else 1.0
    return {"valid": ratio < 0.30, "description": f"EBITDA ratio={ratio:.2f}", "probability": max(0.0, min(1.0, 1.0 - ratio))}