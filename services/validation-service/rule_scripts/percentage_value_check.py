def process(*args):
    try:
        valid=True
        for v in args:
            if v is None or not isinstance(v,(int,float)) or v<0 or v>1:
                valid=False
                break
        return {'valid':valid,'description':'All values within 0-1' if valid else 'Out of range'}
    except Exception as e:
        return {'valid':False,'description':str(e)}