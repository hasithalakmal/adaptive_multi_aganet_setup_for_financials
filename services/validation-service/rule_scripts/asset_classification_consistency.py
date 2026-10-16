def process(*args):
    ta, tangible, intangible = (x if x is not None else 0 for x in args[:3])
    try:
        s = tangible + intangible
        ok = s <= ta
    except Exception:
        ok, s = False, 0
    return {"valid": ok, "description": f"tangible+intangible={s} <= total_assets={ta}"}