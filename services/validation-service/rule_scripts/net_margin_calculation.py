def process(*args):
    if len(args) < 3:
        return {"valid": False, "description": "Missing input fields"}
    ni, sales, pct = args
    try:
        ni = float(ni)
        sales = float(sales)
        pct = float(pct)
    except (TypeError, ValueError):
        return {"valid": False, "description": "Non-numeric value provided"}
    if sales == 0:
        expected = 0.0
    else:
        expected = (ni / sales) * 100.0
    valid = abs(pct - expected) <= max(0.01, abs(expected) * 0.01)
    return {"valid": valid, "description": f"Net margin {pct:.2f}% vs expected {expected:.2f}%"}