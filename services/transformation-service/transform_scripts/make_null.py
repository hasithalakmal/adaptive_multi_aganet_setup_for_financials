_NULL_SENTINELS = {"", " ", "  ", "nan", "NaN", "null", "Null", "NULL", "None", "none", "NA", "N/A", "n/a"}

def process(*args):
    value = args[0]
    if value is None:
        return {"outputs": {"value": None}}
    s = str(value).strip()
    if s in _NULL_SENTINELS:
        return {"outputs": {"value": None}}
    return {"outputs": {"value": value}}
