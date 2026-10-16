def process(*args):
    try:
        debt, liab = args
        if debt is None or liab is None:
            return {"valid": True, "description": "Null values are considered valid"}
        if isinstance(debt, str) or isinstance(liab, str):
            try:
                debt = float(debt)
                liab = float(liab)
            except:
                return {"valid": False, "description": "Non-numeric values"}
        if debt <= liab:
            return {"valid": True, "description": "Debt within liabilities"}
        else:
            return {"valid": False, "description": "Debt exceeds liabilities"}
    except Exception as e:
        return {"valid": False, "description": f"Validation error: {str(e)}"}