def process(*args):
    if len(args)!=3:return {'valid':False,'description':'incorrect number of arguments'}
    grossprofit,sales,grossmarginpct=args
    if sales==0:return {'valid':False,'description':'sales cannot be zero'}
    calc=(grossprofit/sales)*100
    if abs(calc-grossmarginpct)<=1e-6:
        return {'valid':True,'description':'grossmarginpct is correct'}
    else:
        return {'valid':False,'description':'grossmarginpct incorrect, expected %.6f' % calc}