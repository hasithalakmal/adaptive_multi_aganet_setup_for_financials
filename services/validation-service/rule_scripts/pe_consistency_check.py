import math
def process(marketcap, netincome, pe_ratio):
    if netincome == 0 or pe_ratio == 0 or marketcap is None or netincome is None:
        return {"valid": False, "description": "Invalid or zero values for consistency check"}
    calculated = marketcap / netincome
    tolerance = 0.1 * abs(calculated) + 1e-6
    valid = abs(calculated - pe_ratio) <= tolerance
    desc = f"P/E {pe_ratio} vs calculated {calculated:.4f}") if valid else f"P/E mismatch: expected {calculated:.4f}, got {pe_ratio}"
    return {"valid": valid, "description": desc}