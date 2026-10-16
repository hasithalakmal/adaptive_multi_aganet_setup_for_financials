def process(*args):
    try:
        ebitda, operatingincome = args
        valid = ebitda >= operatingincome
        desc = "EBITDA >= Operating Income" if valid else "EBITDA less than Operating Income"
    except Exception as e:
        valid = False
        desc = f"Invalid input: {e}"
    return {"valid": valid, "description": desc}