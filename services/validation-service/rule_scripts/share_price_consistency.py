def process(*args):
    if len(args) != 2:
        return {"valid": False, "description": "Expected 2 arguments"}
    market_cap, shares = args
    try:
        market_cap = float(market_cap)
        shares = float(shares)
    except Exception:
        return {"valid": False, "description": "Non‑numeric input"}
    if shares == 0:
        return {"valid": False, "description": "Shares cannot be zero"}
    price = market_cap / shares
    recon = shares * price
    tol = abs(market_cap) * 1e-4  # 0.01% tolerance
    valid = abs(recon - market_cap) <= tol
    desc = "Consistent" if valid else f"Inconsistent: expected {recon:.6g}, got {market_cap}" 
    return {"valid": valid, "description": desc}
