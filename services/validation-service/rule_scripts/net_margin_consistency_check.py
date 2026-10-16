def process(*args):
    try:
        netincome, sales, netmarginpct = args
        if sales == 0:
            return {"valid": False, "description": "Sales is zero, cannot compute margin"}
        calc = netincome / sales * 100
        diff = abs(calc - netmarginpct)
        tolerance = 0.5  # percent points
        valid = diff <= tolerance
        desc = f"Calculated {calc:.2f}%, reported {netmarginpct:.2f}%, diff {diff:.2f}%"
        return {"valid": valid, "description": desc}
    except Exception as e:
        return {"valid": False, "description": str(e)}