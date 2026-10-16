def process(total_liabilities, current_liabilities, long_term_debt, short_term_debt):
    if any(v is None for k, v in [(total_liabilities, 1), (current_liabilities, 1), (long_term_debt, 1), (short_term_debt, 1)]):
        return {"valid": False, "description": "Missing values"}
    
    base = max(current_liabilities, long_term_debt + short_term_debt)
    valid = total_liabilities >= base
    
    return {
        "valid": valid,
        "description": f"Total liabilities ({total_liabilities}) {'>' if valid else '<'} max(CI ({base}))"
    }