import re
def process(reportyear, fiscalyearend):
    try:
        report_yr = int(reportyear)
        match = re.search(r'(fiscal[^d\\n]*?d', (fiscalyearend or '').lower())
        end_match = re.search(r'([0-9]{4})', (fiscalyearend or ''))
        if end_match:
            fy_year = int(end_match.group(1))
        else:
            fy_year = report_yr
        valid = (fy_year == report_yr)
        return {"valid": valid, "description": f"reportyear={reportyear}, fiscal year end year={fy_year}"}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid fiscal yearend or reportyear"}
