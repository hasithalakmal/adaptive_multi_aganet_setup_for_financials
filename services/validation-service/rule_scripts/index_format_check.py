def process(*args):
    index=args[0]
    valid_set={'S&P 500','NASDAQ','NYSE'}
    return {'valid':index in valid_set,'description':f'Index {index} is "{'valid' if index in valid_set else 'invalid'}"'}