def process(*args):
    try:
        grossprofit, sales, grossmarginpct = args
        if sales == 0:
            return {"valid": False, "description": "sales is zero"}
        calc = (grossprofit / sales) * 100
        if abs(calc - grossmarginpct) <= 0.01:
            return {"valid": True, "description": "within tolerance"}
        else:
            return {"valid": False, "description": f"expected {calc:.2f}"}
    except Exception as e:
        return {"valid": False, "description": str(e)}