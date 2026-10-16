def process(grossprofit, sales, grossmarginpct):
    try:
        if sales is None or sales == 0:
            return {"valid": False, "description": "Sales is zero or None"}
        expected = (grossprofit / sales) * 100
        if abs(expected - grossmarginpct) > 0.01:
            return {"valid": False, "description": f"Gross margin mismatch: expected {expected:.2f}, got {grossmarginpct}"}
        return {"valid": True, "description": "Gross margin consistent"}
    except Exception as e:
        return {"valid": False, "description": f"Error: {str(e)}"}