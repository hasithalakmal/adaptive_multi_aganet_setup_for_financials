def process(*args):
    names=['ticker','company','index','country']
    outputs={}
    for name,val in zip(names,args):
        outputs[name]=val.strip() if isinstance(val,str) else val
    return {'outputs':outputs}
