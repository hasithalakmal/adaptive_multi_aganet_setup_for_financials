def process(*args):
    value = args[0]
    if value is None:
        return {"outputs": {"value": None}}
    return {"outputs": {"value": str(value).strip()}}
