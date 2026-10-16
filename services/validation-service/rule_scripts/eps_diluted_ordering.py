def process(eps_diluted, eps_basic):
    valid = eps_diluted <= eps_basic
    return {"valid": valid, "description": f"Diluted EPS ({eps_diluted}) must be <= Basic EPS ({eps_basic})"} if not valid else {"valid": True, "description": "Validation passed: Diluted EPS is less than or equal to Basic EPS"}