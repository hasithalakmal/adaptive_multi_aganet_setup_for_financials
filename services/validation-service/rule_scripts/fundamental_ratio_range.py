def process(*args):
    try:
        ni, eq = args
        if eq == 0:
            return {"valid": False, "description": "Equity is zero, cannot compute ROE"}
        roe = ni / eq
        if abs(roe) > 2.0:
            return {"valid": False, "description": f"ROE {roe:.2f} outside plausible range (abs > 200%)"}
        return {"valid": True, "description": f"ROE {roe:.2f} within plausible range"}
    except Exception as e:
        return {"valid": False, "description": f"Error: {e}"}