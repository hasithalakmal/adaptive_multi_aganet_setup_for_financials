import re

def process(*args):
    reporting_currency=args[0]
    valid=False
    desc=''
    if isinstance(reporting_currency,str) and len(reporting_currency)==3 and reporting_currency.isupper() and re.match(r'^[A-Z]{3}$',reporting_currency):
        small={'USD','EUR','GBP','JPY','CHF','AUD','CAD','NZD','CNY','HKD'}
        valid=reporting_currency in small
    desc='Valid ISO 4217 currency code.' if valid else 'Invalid or unsupported currency code.'
    return {'valid':valid,'description':desc}
