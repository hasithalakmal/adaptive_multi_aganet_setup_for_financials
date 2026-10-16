def process(*args):
    operating_cf, operating_income = args
    valid = isinstance(operating_cf, (int,float)) and isinstance(operating_income, (int,float)) and operating_cf>=0 and operating_income>=0
    return {'valid':valid,'description':'Operating CF must be non-negative and match input criteria.'}