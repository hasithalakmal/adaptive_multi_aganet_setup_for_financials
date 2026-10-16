def process(netincome, sales, netmarginpct):
    if not sales:
        return {"valid": False, "description": "Sales is zero or null"}
    try:
        a = float(netmarginpct)
        e = float(netincome) / float(sales) * 100
    except Exception:
        return {"valid": False, "description": "Non-numeric input"}
    if (sales < 0 and e == 0 and a != 0) or (sales < 0 and a == 0 and e != 0):
        return {"valid": False, "description": "Sign mismatch: zero margin vs zero income"}
    d = abs(a - e)
    if d <= 0.05 or (round(abs(sales), 2) > 0.05 and d <= round(abs(sales), 2) * 0.05):
        return {"valid": True, "description": "Net margin matches within tolerance"}
    return {"valid": False, "description": f"Mismatch: margin={a:.4f}% vs computed {e:.4f}%"}