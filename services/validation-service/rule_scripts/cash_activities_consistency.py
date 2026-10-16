def process(*args):
    op,inv,fin,net=args
    valid=(op+inv+fin)==net
    desc="" if valid else f"Sum {op+inv+fin} != net_change_in_cash {net}"
    return {"valid":valid,"description":desc}
