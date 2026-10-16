import re

def process(reportyear, fiscalyearend):
    try:
        year = int(reportyear)
        m = re.match(r"\d{4}[-/]", str(fiscalyearend))
        if not m: return {"valid": False, "description": "Fiscal year end date must start with a 4-digit year"}
        y = int(str(fiscalyearend)[:4])
        d, mo = str(fiscalyearend)[5:], str(fiscalyearend)[8:10]
        int(d); int(mo)
        if mo < 7: year_end = year + 1
        else: year_end = year
        valid = y in (year, year + 1)
        return {"valid": valid, "description": "Fiscal year end aligns with report year"}
    except Exception as e: return {"valid": False, "description": str(e)}