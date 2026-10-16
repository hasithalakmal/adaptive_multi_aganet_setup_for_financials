def process(*args):
    eps_basic, eps_diluted = args
    valid = isinstance(eps_basic, (int, float)) and isinstance(eps_diluted, (int, float)) and eps_diluted <= eps_basic
    return {"valid": valid, "description": "Diluted EPS <= Basic EPS"}
