def process(*args):
    pat, eps = args
    valid = True
    description = "OK"
    if pat is None or eps is None:
        valid = False
        description = "Missing values"
    else:
        if pat != 0 and eps == 0:
            valid = False
            description = "PAT non-zero but EPS is zero"
        elif (pat > 0 and eps < 0) or (pat < 0 and eps > 0):
            valid = False
            description = "Sign mismatch between PAT and EPS"
    return {"valid": valid, "description": description}