def process(*args):
    netincome, sales, netmarginpct = args
    try:
        if sales == 0:
            return {"valid": False, "description": "sales is zero; division by zero"}
        calc = (netincome / sales) * 100
        valid = abs(calc - netmarginpct) <= 0.01
        desc = f"calc={calc:.2f}, netmarginpct={netmarginpct}"
        return {"valid": valid, "description": desc}
    except Exception as e:
        return {"valid": False, "description": str(e)}