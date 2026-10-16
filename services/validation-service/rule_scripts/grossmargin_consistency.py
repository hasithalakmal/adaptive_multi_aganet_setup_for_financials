def process(*args):
    try:
        grossprofit, sales, grossmarginpct = args
        if sales == 0:
            return {"valid": False, "description": "sales is zero, cannot compute margin"}
        calc = grossprofit / sales
        # allow small rounding differences
        if abs(calc - grossmarginpct) <= 1e-6:
            return {"valid": True, "description": "grossmarginpct matches grossprofit/sales"}
        return {"valid": False, "description": f"expected {calc:.6f}, got {grossmarginpct}"}
    except Exception as e:
        return {"valid": False, "description": str(e)}