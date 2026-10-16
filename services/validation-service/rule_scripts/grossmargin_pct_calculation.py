def process(*args):
    grossprofit, sales = args
    try:
        if sales == 0:
            return {"valid": False, "description": "sales cannot be zero"}
        calc = (grossprofit / sales) * 100
        diff = abs(calc - args[2] if len(args)>2 else 0)
        if diff <= 0.01:
            return {"valid": True, "description": "grossmarginpct is correct"}
        else:
            return {"valid": False, "description": f"expected {calc:.2f}, got {args[2] if len(args)>2 else 'N/A'}"}
    except Exception as e:
        return {"valid": False, "description": str(e)}