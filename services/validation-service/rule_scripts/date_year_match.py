import re

def process(*args):
    fiscalyearend, reportyear = args
    # Extract year from fiscalyearend using regex
    match = re.search(r"(\d{4})", fiscalyearend)
    if not match:
        return {"valid": False, "description": "Fiscal year end does not contain a 4-digit year"}
    fy_year = match.group(1)
    # Normalize reportyear to string
    report_year_str = str(reportyear)
    valid = fy_year == report_year_str
    desc = f"Fiscal year end year {fy_year} {'matches' if valid else 'does not match'} report year {report_year_str}"
    return {"valid": valid, "description": desc}}
