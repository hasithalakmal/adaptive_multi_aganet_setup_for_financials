def process(*args):
    reporting_currency=args[0]
    valid=bool(re.match(r'^[A-Z]{3}$',reporting_currency)) and reporting_currency in {'USD','EUR','GBP','JPY','CHF'}
    return {'valid':valid,'description':f"{reporting_currency} is {'valid' if valid else 'invalid'} ISO 4217"}
