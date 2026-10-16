def process(reporting_currency):
    if reporting_currency is None:
        code = ''
    else:
        code = reporting_currency.upper().strip()
    return {"outputs": {"reporting_currency": code}}