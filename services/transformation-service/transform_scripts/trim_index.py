def process(*args):
    index=args[0]
    if not isinstance(index,str):
        return {"outputs":{"index":None}}
    return {"outputs":{"index":index.strip()}}
