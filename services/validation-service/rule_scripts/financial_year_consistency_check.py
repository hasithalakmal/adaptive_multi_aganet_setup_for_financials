import re

def process(*args):
    fiscalyearend, reportyear = args
    # extract year (first 4-digit number) from fiscalyearend string
    m = re.search(r"(\d{4})", str(fiscalyearend) or "")
    try:
        fy = int(m.group(1)) if m else None
        ry = int(reportyear)
    except Exception:
        return {"valid": False, "description": "Invalid input format"}
    if fy is None:
        return {"valid": False, "description": "Fiscal year not found"}
    valid = fy == ry or fy == ry + 1 or fy == ry - 1
    desc = "Fiscal year matches report year" if fy == ry else "Fiscal year within one year offset of report year" if valid else "Fiscal year inconsistent with report year"
    return {"valid": valid, "description": desc}
