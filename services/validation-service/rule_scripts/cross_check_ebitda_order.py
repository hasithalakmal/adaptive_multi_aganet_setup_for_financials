def process(ebitda, operatingincome):
    valid = ebitda >= operatingincome
    return {"valid": valid, "description": "EBITDA is generally greater than or equal to Operating Income"}