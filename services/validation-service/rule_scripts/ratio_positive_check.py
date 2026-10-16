def process(*args):
    valid=True
    desc=''
    for i,val in enumerate(args,1):
        try:
            if float(val)<=0:
                valid=False
                desc=f'Field {i} not positive'
                break
        except Exception:
            valid=False
            desc=f'Field {i} not numeric'
            break
    return {'valid':valid,'description':desc}