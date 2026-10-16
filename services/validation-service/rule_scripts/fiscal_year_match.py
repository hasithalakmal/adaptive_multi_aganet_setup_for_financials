def process(*args):
    fiscalyearend, reportyear = args
    def get_year(val):
        if isinstance(val, int):
            return val
        if isinstance(val, str):
            import re
            m = re.search(r"(\d{4})", val)
            return int(m.group(1)) if m else None
        return None
    fy_year = get_year(fiscalyearend)
    rpt_year = get_year(reportyear)
    valid = fy_year is not None and rpt_year is not None and fy_year == rpt_year
    desc = f"Fiscal year end year {'matches' if valid else 'does not match'} report year"
    return {"valid": valid, "description": desc}}
