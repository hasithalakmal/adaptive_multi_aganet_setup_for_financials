def process(*args):
    sales = args[0]
    valid = isinstance(sales, (int, float)) and sales > 0
    return {"valid": valid, "description": "Sales must be strictly greater than zero"}