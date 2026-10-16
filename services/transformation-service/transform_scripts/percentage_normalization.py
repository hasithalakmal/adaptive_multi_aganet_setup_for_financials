def process(*args):
    fields=['payout','roe','roa','gm','om','nm']
    out={}
    for name,val in zip(fields,args):
        if isinstance(val,(int,float)) and 0<=val<=1:
            val*=100
        out[name]=val
    return {'outputs':out}
