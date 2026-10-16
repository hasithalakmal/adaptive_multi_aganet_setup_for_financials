import re

def process(market_cap_b_usd):
    try:
        mc = float(market_cap_b_usd)
        valid = mc * 1000 > 0 and re.match(r"^[\d.]+$", str(market_cap_b_usd).strip()) is not None
    except (ValueError, TypeError):
        valid = False
    return {"valid": valid, "description": "market_cap_b_usd must be positive (billions, converted to >0 millions)"}