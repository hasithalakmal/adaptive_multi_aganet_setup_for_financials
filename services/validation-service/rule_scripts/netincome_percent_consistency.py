def process(sales, netincome, netmarginpct):
    for v in (sales, netincome, netmarginpct):
        if not isinstance(v, (int, float)) or v is None:
            return {"valid": False, "description": "Non-numeric input"}
    if abs(sales) < 1e-9:
        expected = 0.0
    else:
        expected = (netincome / float(sales)) * 100.0
    actual = float(netmarginpct)
    ok = (abs(expected) < 1e-9 and abs(actual) < 1e-9) or (expected != 0 and abs((actual - expected) / expected) <= 0.02)
    return {"valid": ok, "description": "Net margin percent consistent with netincome/sales" if ok else "Net margin percent deviates from netincome/sales by >2%"}