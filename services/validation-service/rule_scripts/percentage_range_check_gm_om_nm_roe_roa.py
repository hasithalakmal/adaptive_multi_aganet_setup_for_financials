def process(*args):
    names=['gm','om','nm','roe','roa']
    vals=dict(zip(names,args))
    for n,v in vals.items():
        try:
            f=float(v)
        except Exception:
            return {'valid':False,'description':f"{n} not a number"}
        if f<-1 or f>1:
            return {'valid':False,'description':f"{n} out of range [-1,1]: {f}"}
    return {'valid':True,'description':'All values within [-1,1]'}