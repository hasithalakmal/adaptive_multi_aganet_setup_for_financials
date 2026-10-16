def process(gross_earnings,selling_general_admin):
    try:
        profit=gross_earnings-selling_general_admin
        valid=abs(profit-0)<1e-9
        desc='profit_before_interest_tax matches gross_earnings - selling_general_admin' if valid else f'invalid: expected {profit} but got 0'
    except Exception as e:
        valid=False
        desc=str(e)
    return {'valid':valid,'description':desc}