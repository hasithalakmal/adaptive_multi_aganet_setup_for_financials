def process(*args):
    netincome, sales, netmarginpct = args
    try:
        exp = (float(netincome)/float(sales))*100 if float(sales)!=0 else None
    except Exception:
        exp=None
    if exp is None:
        return {"valid":False,"description":"sales zero or invalid numbers"}
    if abs(exp-netmarginpct)<=1e-6:
        return {"valid":True,"description":"netmarginpct matches calculation"}
    return {"valid":False,"description":"netmarginpct does not match calculation (expected {0:.2f})".format(exp)}}