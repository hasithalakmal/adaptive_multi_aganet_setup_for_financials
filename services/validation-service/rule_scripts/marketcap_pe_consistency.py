import math
def process(marketcap, pe_ratio, eps):
    if marketcap is None or pe_ratio is None or eps is None or pe_ratio == 0 or eps == 0:
        return {"valid": True, "description": "Skipped: missing or zero values"}
    shares_implied = marketcap / (pe_ratio * eps)
    valid = math.isclose(shares_implied, 1, rel_tol=0.01)
    desc = f"Ratio {shares_implied:.4f} {'consistent' if valid else 'inconsistent'}"
    return {"valid": valid, "description": desc}