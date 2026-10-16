import pandas as pd

def process(profit_before_interest_tax, finance_costs, profit_before_tax):
    try:
        pbit = float(profit_before_interest_tax)
        fc = float(finance_costs)
        pbt = float(profit_before_tax)
        valid = pbit - fc == pbt
    except (ValueError, TypeError):
        valid = False
        pbit = fc = pbt = 0
    if valid:
        desc = "Profits match correctly."
    else:
        desc = f"Mismatch: {pbit - fc} != {pbt}"
    return {"valid": valid, "description": desc}