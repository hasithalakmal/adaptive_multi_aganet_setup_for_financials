def process(netincome, sales, netmarginpct):
    if sales == 0:
        return {"valid": False, "description": "Sales is zero, cannot calculate net margin."}
    actual = (netincome / sales) * 100
    if abs(actual - netmarginpct) < 0.01:
        return {"valid": True, "description": f"Net margin % matches: {actual:.2f}%"}
    else:
        return {"valid": False, "description": f"Mismatch: expected {actual:.2f}%, got {netmarginpct}%"}