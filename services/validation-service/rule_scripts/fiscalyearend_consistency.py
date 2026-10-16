import re

def process(*args):
    fiscalyearend, reportyear = args
    desc = ''
    try:
        fy_year = int(re.match(r'^(\d{4})', str(fiscalyearend)).group(1))
        rpt_year = int(reportyear)
        valid = fy_year in (rpt_year, rpt_year + 1)
        desc = f'Fiscal year end year {fy_year} matches report year {rpt_year} or is next year.' if valid else f'Fiscal year end year {fy_year} does not align with report year {rpt_year}.'
    except Exception as e:
        valid = False
        desc = f'Error parsing dates: {e}'
    return {"valid": valid, "description": desc}
