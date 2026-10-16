def process(*args):
    shareholders_equity, retained_earnings, minority_interest = args
    valid = abs(shareholders_equity - (retained_earnings + minority_interest)) < 1e-6
    if valid:
        return {"valid": True, "description": "Shareholders equity matches the sum of retained earnings and minority interest."}
    else:
        return {"valid": False, "description": "Shareholders equity does not match the sum of retained earnings and minority interest."}
