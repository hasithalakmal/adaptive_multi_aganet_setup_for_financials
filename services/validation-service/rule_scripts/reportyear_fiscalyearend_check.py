import re

def process(*args):
    reportyear, fiscalyearend = args
    year_match = re.match(r"^\d{4}", fiscalyearend)
    if not year_match:
        return {"valid": False, "description": "Fiscal year end format invalid"}
    fy_year = year_match.group(0)
    valid = str(reportyear) == fy_year
    desc = "Report year matches fiscal year end" if valid else f"Report year {reportyear} does not match fiscal year end {fiscalyearend}" 
    return {"valid": valid, "description": desc}}
