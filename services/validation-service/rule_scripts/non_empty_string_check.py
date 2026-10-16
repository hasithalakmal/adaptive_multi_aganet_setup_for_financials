def process(*args):
    field=args[0] if args else None
    if isinstance(field,str) and field.strip():
        return {'valid':True,'description':'non-empty string'}
    return {'valid':False,'description':'field must be a non-empty string'}