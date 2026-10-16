def process(netincome, sales, netmarginpct):
    if sales is None or sales == 0 or netincome is None or netmarginpct is None:
        return {"valid": False, "description": "Missing or zero sales/netincome/netmarginpct"}
    try:
        calc = (netincome / sales) * 100
        if abs(calc - netmarginpct) < 1.0:
            return {"valid": True, "description": "Net margin consistent"}
        else:
            return {"valid": False, "description": f"Net margin mismatch: calculated {calc:.2f}", "}"}
    except Exception:
        return {"valid": False, "description": "Invalid values for calculation"}