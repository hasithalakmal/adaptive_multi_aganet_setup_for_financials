def process(*args):
    grossp, opinc, netinc = args
    TOL = 0.05
    g = (grossp or 0) * TOL
    o = (opinc or 0) * TOL
    n = (netinc or 0) * TOL
    valid = (grossp or 0) >= (opinc or 0) - g and (opinc or 0) >= (netinc or 0) - n
    desc = f"Gross profit {grossp:.2f} >= op income {opinc:.2f} >= net income {netinc:.2f} (tolerance {TOL:.0%})"
    return {"valid": valid, "description": desc}