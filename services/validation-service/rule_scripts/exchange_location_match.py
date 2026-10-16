def process(fiscal_year):
    if isinstance(fiscal_year, int) and 2000 <= fiscal_year <= 2030:
        return {"valid": True, "description": f"Fiscal year {fiscal_year} is within expected range."}
    else:
        return {"valid": False, "description": f"Fiscal year {fiscal_year} is not a valid integer in range [2000, 2030]."}