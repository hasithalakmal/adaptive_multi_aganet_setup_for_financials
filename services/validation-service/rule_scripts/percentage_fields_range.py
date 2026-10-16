def process(*args):
    fields=['gm','om','nm','roe','roa']
    for name,val in zip(fields,args):
        try:
            v=float(val)
        except Exception:
            return {'valid':False,'description':f'{name} not numeric'}
        if not (0<=v<=100):
            return {'valid':False,'description':f'{name} out of range'}
    return {'valid':True,'description':'All percentages within 0-100'}