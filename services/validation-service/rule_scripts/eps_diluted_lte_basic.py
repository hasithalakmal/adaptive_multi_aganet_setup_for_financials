def process(eps_diluted, eps_basic):
    if eps_basic is None or eps_diluted is None:
        return {"valid": True, "description": "Skipped validation due to None values"}
    if eps_basic > 0 and eps_diluted > eps_basic:
        return {"valid": False, "description": f"Diluted EPS ({eps_diluted}) should be <= Basic EPS ({eps_basic})"}
    return {"valid": True, "description": "Diluted EPS is <= Basic EPS or validation not applicable"}