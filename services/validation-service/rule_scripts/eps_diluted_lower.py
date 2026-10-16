def process(eps_basic, eps_diluted):
    try:
        basic = float(eps_basic)
        diluted = float(eps_diluted)
        valid = diluted <= basic
        description = "Diluted EPS <= Basic EPS" if valid else "Diluted EPS > Basic EPS"
        return {"valid": valid, "description": description}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid numeric input"}