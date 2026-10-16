def process(profit_before_interest_tax, finance_costs, profit_before_tax):
    try:
        pbit = float(profit_before_interest_tax)
        fc = float(finance_costs)
        pbt = float(profit_before_tax)
        valid = abs(pbit - fc - pbt) < 0.01
        desc = f"Correct: {pbit} - {fc} = {pbt}" if valid else f"Mismatch: {pbit} - {fc} = {pbit - fc}, expected {pbt}"
        return {"valid": valid, "description": desc}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid numeric input"}