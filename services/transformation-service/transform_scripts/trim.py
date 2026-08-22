def process(*args):
    value = args[0]
    result = str(value).strip() if value is not None else None
    return {"outputs": {"value": result}}
