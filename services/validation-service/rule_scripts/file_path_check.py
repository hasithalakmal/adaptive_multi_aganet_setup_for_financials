def process(*args):
    path=args[0]
    valid=bool(path and path.endswith('.csv') and ('/' in path or '\\' in path))
    return {'valid':valid,'description':"valid file path" if valid else "invalid file path"}
