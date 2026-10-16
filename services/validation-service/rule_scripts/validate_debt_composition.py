def process(long_term_debt, short_term_debt, total_liabilities):
    if any(x is None for x in [long_term_debt, short_term_debt, total_liabilities]):
        return {"valid": False, "description": "Missing required fields"}
    try:
        total_debt = long_term_debt + short_term_debt
        if total_liabilities > 0 and total_debt > total_liabilities * 1.5:
            return {"valid": False, "description": f"Total debt ({total_debt}) significantly exceeds total liabilities ({total_liabilities})"}
    except Exception as e:
        return {"valid": False, "description": f"Error processing values: {str(e)}"}
    return {"valid": True, "description": "Debt composition is valid"}