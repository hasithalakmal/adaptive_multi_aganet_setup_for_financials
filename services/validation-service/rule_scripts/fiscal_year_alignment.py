import re

def process(reportyear, fiscalyearend):
    if reportyear is None or fiscalyearend is None:
        return {"valid": False, "description": "Missing required values"}
    try:
        ry = int(reportyear)
    except (ValueError, TypeError):
        return {"valid": False, "description": "reportyear is not a valid integer"}
    fm = re.findall(r"\d{4}", str(fiscalyearend))
    if not fm:
        return {"valid": False, "description": "No year found in fiscalyearend"}
    fy_year = int(fm[0])
    same_period = (ry == fy_year) or (ry == fy_year - 1)
    return {"valid": same_period, "description": f"reportyear={ry} vs fiscalyearend year={fy_year}"}
