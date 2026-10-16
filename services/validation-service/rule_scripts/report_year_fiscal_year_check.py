def process(*args):
    fiscalyearend, reportyear = args
    def get_year(val):
        try:
            return int(val.split('-')[0])
        except Exception:
            return None
    fy_year = get_year(fiscalyearend)
    try:
        r_year = int(reportyear)
    except Exception:
        r_year = None
    if fy_year is None or r_year is None:
        return {"valid": False, "description": "Invalid input format"}
    if fy_year == r_year:
        return {"valid": True, "description": "Fiscal year end matches report year"}
    return {"valid": False, "description": f"Fiscal year end {fy_year} does not match report year {r_year}"}
