def process(*args):
    exchange = args[0] if args else ""
    upper = str(exchange).strip().upper() if exchange is not None else ""
    return {"outputs": {"exchange": upper}}