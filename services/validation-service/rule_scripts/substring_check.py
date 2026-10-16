def process(*args):
    val=args[0] if args else ''
    req=['gcc','financial','data']
    ok=all(s in val for s in req)
    return {'valid':ok,'description':('All substrings present' if ok else 'Missing required substrings')}
