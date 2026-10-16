import datetime, re

def process(*args):
    fiscalyearend, reportyear = args
    try:
        # accept YYYY-MM-DD or YYYY/MM/DD or YYYYMMDD
        m = re.sub(r"[^0-9]","",str(fiscalyearend))
        if len(m)==8:
            fy = datetime.datetime.strptime(m, "%Y%m%d").date()
        else:
            fy = datetime.datetime.fromisoformat(str(fiscalyearend)).date()
        ry = int(str(reportyear))
        valid = fy.year == ry
        desc = "Fiscal year end is within reported year" if valid else "Fiscal year end year {} does not match report year {}".format(fy.year, ry)
    except Exception as e:
        valid = False
        desc = f"Invalid input: {e}"
    return {"valid": valid, "description": desc}
