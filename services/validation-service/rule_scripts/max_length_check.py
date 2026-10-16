def process(*args):
    col=args[0]
    # Determine reasonable max length (255 chars)
    max_len=255
    # If pandas Series, compute max string length; else treat as single value
    try:
        lengths=col.astype(str).map(len)
        over=lengths>max_len
        valid=not over.any()
    except Exception:
        val=str(col)
        valid=len(val)<=max_len
    desc='All values within {} chars'.format(max_len) if valid else 'Found values exceeding {} chars'.format(max_len)
    return {'valid':valid,'description':desc}
