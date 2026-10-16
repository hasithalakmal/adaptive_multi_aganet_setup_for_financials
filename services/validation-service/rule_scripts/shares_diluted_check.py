def process(shares_basic_m, shares_diluted_m):
    if shares_diluted_m is None or shares_basic_m is None:
        is_valid = False
        description = "Missing shares_diluted_m or shares_basic_m."
    else:
        try:
            is_valid = shares_diluted_m >= shares_basic_m
        except TypeError:
            is_valid = False
        description = "shares_diluted_m >= shares_basic_m" if is_valid else "shares_diluted_m must be >= shares_basic_m."
    return {"valid": is_valid, "description": description}