def process(*args):
    fiscalyearend, reportyear = args
    # extract year from fiscalyearend (supports YYYY or YYYY-MM-DD)
    fy = str(fiscalyearend).split('-')[0]
    ry = str(reportyear)
    if fy == ry:
        return {"valid": True, "description": "Fiscal year end matches report year."}
    return {"valid": False, "description": f"Fiscal year end year {fy} does not match report year {ry}."}