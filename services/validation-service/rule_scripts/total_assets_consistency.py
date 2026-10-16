def process(*args):
    total, intangible, tangible, current = args
    try:
        total=float(total)
        intangible=float(intangible)
        tangible=float(tangible)
        current=float(current)
        valid=abs(total-(intangible+tangible+current))<1e-6
    except Exception:
        valid=False
    return {'valid':valid,'description':'total_assets consistency check'}