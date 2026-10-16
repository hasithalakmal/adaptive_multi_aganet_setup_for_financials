def process(*args):
    if len(args)!=3:return{'valid':False,'description':'incorrect number of arguments'}
    netincome,sales,netmarginpct=args
    try:
        netincome=float(netincome);sales=float(sales);netmarginpct=float(netmarginpct)
    except Exception:
        return{'valid':False,'description':'non numeric value'}
    if sales==0:
        return{'valid':False,'description':'sales is zero'}
    expected=(netincome/sales)*100
    if abs(expected-netmarginpct)<=0.01:
        return{'valid':True,'description':''}
    else:
        return{'valid':False,'description':f'netmarginpct {netmarginpct} differs from expected {expected:.2f}'}