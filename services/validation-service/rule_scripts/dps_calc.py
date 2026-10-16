import math

def process(dps, shares_basic_m, net_income_m_usd):
    if any(math.isnan(x) for x in [dps, shares_basic_m, net_income_m_usd]):
        return {"valid": True, "description": "Insufficient data (NaN present), skipping validation."}
    if net_income_m_usd > 0:
        implied = dps * shares_basic_m
        payout = implied / net_income_m_usd
        if payout > 0.8:
            return {"valid": False, "description": f"Payout ratio {payout:.1%} is unusually high (>80%) for positive Net Income."}
        return {"valid": True, "description": f"Payout ratio {payout:.1%} is within a plausible range."}
    else:
        if dps < 0:
            return {"valid": False, "description": "Negative DPS is not expected."}
        return {"valid": True, "description": "DPS is non-negative, which is logical for non-positive Net Income (checks retained earnings logic indirectly)."}