def process(gross_earnings, selling_general_admin, profit_before_interest_tax):
    try:
        ge = float(gross_earnings)
        sga = float(selling_general_admin)
        pbit = float(profit_before_interest_tax)
    except (TypeError, ValueError):
        return {"valid": False, "description": "Non-numeric values provided."}
    expected = ge - sga
    if abs(expected - pbit) < 1e-6:
        return {"valid": True, "description": "Gross earnings - SGA matches PBIT."}
    return {"valid": False, "description": f"Gross earnings - SGA = {expected}, but PBIT = {pbit} (diff: {abs(expected - pbit)})."}