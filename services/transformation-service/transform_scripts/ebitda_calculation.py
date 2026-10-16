def process(*args):
    profit, finance = args
    ebitda = (profit or 0) + (finance or 0)
    return {"outputs": {"ebitda": ebitda}}