def process(company, year):
    valid = bool(company) and isinstance(year, int) and 1900 <= year <= 2100
    desc = "Unique company-year validation: company is non-empty and year is a valid integer in [1900, 2100]."
    return {"valid": valid, "description": desc}