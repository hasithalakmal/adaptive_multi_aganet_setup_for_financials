def process(*args):
    fiscalyearend, reportyear = args
    try:
        year = int(str(fiscalyearend)[:4])
        rpt = int(reportyear)
        valid = year == rpt
        desc = "Fiscal year end matches report year" if valid else f"Fiscal year end year {year} differs from report year {rpt}"
    except Exception as e:
        valid = False
        desc = f"Invalid input: {e}"
    return {"valid": valid, "description": desc}
