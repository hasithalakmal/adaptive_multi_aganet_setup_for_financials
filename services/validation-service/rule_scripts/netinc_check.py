def process(*args):
    try:
        opinc, netinc = args
        opinc=float(opinc)
        netinc=float(netinc)
        valid=netinc<=opinc
        desc="net income within operating income" if valid else "net income exceeds operating income"
    except Exception as e:
        valid=False
        desc=str(e)
    return {"valid":valid,"description":desc}
