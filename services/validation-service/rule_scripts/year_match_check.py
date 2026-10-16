def process(*args):
    fiscalyearend, reportyear = args
    try:
        fiscal_year = int(fiscalyearend.split('-')[0]) if isinstance(fiscalyearend,str) else None
        report_year = int(reportyear)
    except Exception:
        return {'valid': False, 'description': 'Invalid year format'}
    if fiscal_year is None:
        return {'valid': False, 'description': 'Fiscal year missing'}
    return {'valid': fiscal_year==report_year, 'description': 'Fiscal year matches report year' if fiscal_year==report_year else 'Fiscal year does not match report year'}