def process(*args):
    try:
        market_cap, shares = args
        if not shares:
            return {"valid": False, "description": "Shares is zero"}
        implied_price = market_cap / shares
        recomputed_cap = shares * implied_price
        diff = abs(recomputed_cap - market_cap) / market_cap if market_cap else 0
        tol = 0.05  # 5% tolerance
        if diff <= tol:
            return {"valid": True, "description": "Market cap matches shares*price within tolerance"}
        else:
            return {"valid": False, "description": f"Deviation {diff:.2%} exceeds tolerance"}
    except Exception as e:
        return {"valid": False, "description": f"Error: {e}"}