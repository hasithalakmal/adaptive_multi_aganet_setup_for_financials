import re
def process(*args):
    reporting_period=args[0] if args else None
    valid=False
    if isinstance(reporting_period,str):
        if re.fullmatch(r'\d{4}-(0[1-9]|1[0-2])',reporting_period):
            valid=True
        elif re.fullmatch(r'\d{4}-Q[1-4]',reporting_period):
            valid=True
    desc='Valid' if valid else 'Invalid reporting_period format; expected YYYY-MM or YYYY-QX'
    return {'valid':valid,'description':desc}