import pandas as pd

def process(*args):
    fiscalyearend, reportyear = args
    try:
        fy = pd.to_datetime(fiscalyearend)
        ry = int(reportyear)
        cutoff = pd.Timestamp(year=ry, month=1, day=1)
        valid = fy >= cutoff
        desc = "Fiscal year end is on or after Jan 1 of report year" if valid else "Fiscal year end precedes Jan 1 of report year"
    except Exception as e:
        valid = False
        desc = f"Invalid input: {e}"
    return {"valid": valid, "description": desc}
