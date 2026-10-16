import re

def process(*args):
    fiscalyearend, reportyear = args[:2]
    # Expect fiscalyearend as YYYY-MM-DD or YYYY/MM/DD
    m = re.match(r"^(\d{4})[-/]\d{2}[-/]\d{2}$", str(fiscalyearend))
    try:
        ry = int(reportyear)
    except Exception:
        return {"valid":False,"description":"reportyear not an integer"}
    if not m:
        return {"valid":False,"description":"fiscalyearend not a valid date"}
    fy = int(m.group(1))
    if fy == ry:
        return {"valid":True,"description":"Fiscal year end matches report year"}
    return {"valid":False,"description":f"Fiscal year end year {fy} differs from report year {ry}"}