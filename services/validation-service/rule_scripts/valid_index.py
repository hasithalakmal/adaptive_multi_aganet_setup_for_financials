def process(*args):
    index=args[0]
    valid_values={'S&P500','NASDAQ','DJIA','FTSE','DAX'}
    if isinstance(index,str) and index.strip() in valid_values:
        return {'valid':True,'description':f"{index} is a recognized market index."}
    return {'valid':False,'description':f"{index} is not a recognized market index."}