def process(*args):
    try:
        debt, equity = args
        if equity == 0:
            return {"valid": False, "description": "Equity is zero, cannot compute ratio"}
        ratio = debt / equity
        if 0 <= ratio <= 10:
            return {"valid": True, "description": f"Debt-to-Equity ratio {ratio:.2f} within bounds"}
        else:
            return {"valid": False, "description": f"Debt-to-Equity ratio {ratio:.2f} out of bounds (0‑10)"}
    except Exception as e:
        return {"valid": False, "description": f"Invalid input: {e}"}