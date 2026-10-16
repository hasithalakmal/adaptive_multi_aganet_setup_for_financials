def process(*args):
    try:
        ce = args[0]
        valid = isinstance(ce, (int, float)) and ce >= 0
        desc = "capital_expenditure is non‑negative" if valid else "capital_expenditure must be a non‑negative number"
        return {"valid": valid, "description": desc}
    except Exception as e:
        return {"valid": False, "description": str(e)}