def process(*args):
    val=args[0]
    is_valid=bool(val and str(val).strip())
    return {"valid":is_valid,"description":'' if is_valid else 'empty string'}