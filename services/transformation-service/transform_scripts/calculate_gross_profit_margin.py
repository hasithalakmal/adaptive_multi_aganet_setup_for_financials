def process(*args):
    if len(args) != 2:
        return {'outputs': {}}
    try:
        total_sales = float(args[0])
        gross_profit = float(args[1])
        if total_sales > 0 and gross_profit >= 0:
            outputs = {'gross_profit_margin': (gross_profit / total_sales) * 100}
        else:
            return {'outputs': {}}
    except ValueError:
        return {'outputs': {}}
    return {'outputs': outputs}