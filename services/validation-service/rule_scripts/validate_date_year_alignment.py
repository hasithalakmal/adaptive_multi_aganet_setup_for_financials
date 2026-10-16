import re

def process(reportyear, fiscalyearend):
    try:
        ry = int(reportyear)
        fy_str = str(fiscalyearend).strip()
        fy_year = int(re.search(r'(\d{4})', fy_str).group(1))
        valid = (ry <= fy_year <= ry + 1)
        description = f"fiscalyearend year {fy_year} within range [{ry}, {ry + 1}]"
    except Exception:
        valid = False
        description = f"Invalid format: reportyear={reportyear}, fiscalyearend={fiscalyearend}"
    return {"valid": valid, "description": description}