def process(*args):
    reporting_currency=args[0]
    is_valid=isinstance(reporting_currency,str) and len(reporting_currency)==3
    desc="Reporting currency must be exactly 3 characters"
    return {"valid":is_valid,"description":desc}
