import math

def process(*args):
    mcap, shares = args
    if mcap is None or shares is None or shares == 0 or math.isnan(mcap) or math.isnan(shares) or math.isinf(mcap) or math.isinf(shares):
        return {"valid": False, "description": "Invalid or missing data"}
    price = mcap / shares
    if 0.10 <= price <= 10000:
        return {"valid": True, "description": "Implied stock price is within a valid range."}
    else:
        return {"valid": False, "description": f"Implied stock price {price:.2f} is out of range [0.10, 10000]."}