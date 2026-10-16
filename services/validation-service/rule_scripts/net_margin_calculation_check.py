def process(*args):
    if len(args)<3:
        return {"valid":False,"description":"Insufficient arguments"}
    netincome,sales,netmarginpct=args[:3]
    try:
        netincome=float(netincome);sales=float(sales);netmarginpct=float(netmarginpct)
    except:
        return {"valid":False,"description":"Non-numeric values"}
    if sales==0:
        return {"valid":False,"description":"Sales zero, division by zero"}
    expected=(netincome/sales)*100
    return {"valid":abs(expected-netmarginpct)<=0.01,"description":"Net margin matches" if abs(expected-netmarginpct)<=0.01 else "Net margin mismatch"}
