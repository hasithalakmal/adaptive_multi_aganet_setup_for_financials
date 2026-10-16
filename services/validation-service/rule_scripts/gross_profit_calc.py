def process(*args):
    gross_profit, revenue, cost = args
    try:
        expected = float(revenue) - float(cost)
        ok = abs(float(gross_profit) - expected) < 1e-6
        return {"valid": ok, "description": "matches" if ok else f"expected {expected}"}
    except Exception as e:
        return {"valid": False, "description": str(e)}}