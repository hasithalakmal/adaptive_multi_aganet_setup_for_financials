def process(*args):
    value = args[0]
    result = str(value).lower() if value is not None else None
    return {"outputs": {"value": result}}
