def process(*args):
    ebitda, operatingincome = args
    valid = ebitda >= operatingincome
    return {
        "valid": valid,
        "description": f"EBITDA ({ebitda}) should be >= Operating Income ({operatingincome})"
    }