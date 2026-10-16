def process(*args):
    try:
        net, op, sales = args
        valid = net <= op and net <= sales
        desc = "netincome is consistent" if valid else "netincome exceeds operating income or sales"
        return {"valid": valid, "description": desc}
    except Exception as e:
        return {"valid": False, "description": f"error: {e}"}