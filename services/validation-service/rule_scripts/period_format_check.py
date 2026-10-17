def process(*args):
    period=args[0]
    valid=period in {'Q1','Q2','Q3','Q4','YTD'}
    return {'valid':valid,'description':f'period={period} is {'valid' if valid else 'invalid'}'}