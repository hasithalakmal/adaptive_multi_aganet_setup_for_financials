def process(*args):
    try:
        netincome, sales, netmarginpct = args
        if sales == 0:
            return {"valid": False, "description": "Sales is zero, cannot compute margin"}
        expected = netincome / sales
        tolerance = 1e-2  # 1% absolute tolerance
        if abs(expected - netmarginpct) <= tolerance:
            return {"valid": True, "description": "Net margin within tolerance"}
        return {"valid": False, "description": f"Expected {expected:.4f}, got {netmarginpct:.4f}"}
    except Exception as e:
        return {"valid": False, "description": str(e)}