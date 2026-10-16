def process(*args):
    pe, pb, ps = args
    valid = True
    desc = []
    if not (0 < pe <= 1000):
        valid = False; desc.append('pe_ratio')
    if not (0 < pb <= 20):
        valid = False; desc.append('pb_ratio')
    if not (0 < ps <= 200):
        valid = False; desc.append('ps_ratio')
    return {"valid":valid,"description":', '.join(desc)}