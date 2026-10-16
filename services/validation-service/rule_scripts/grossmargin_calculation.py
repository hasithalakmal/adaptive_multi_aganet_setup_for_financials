def process(*args):
    try:
        gm_pct, profit, sales = args
        if sales == 0:
            return {"valid": False, "description": "Sales cannot be zero"}
        calc = profit / sales * 100
        if abs(gm_pct - calc) <= 0.01 * max(1, abs(calc)):
            return {"valid": True, "description": "Gross margin percent matches calculation"}
        return {"valid": False, "description": f"Expected {calc:.2f}, got {gm_pct}"}
    except Exception as e:
        return {"valid": False, "description": str(e)}