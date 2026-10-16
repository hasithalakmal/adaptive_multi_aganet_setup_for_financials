def process(*args):
    pe,pb,ps=args
    def ok(v):
        return isinstance(v,(int,float)) and v>0
    valid=ok(pe) and ok(pb) and ok(ps)
    if valid:
        desc="All ratios positive"
    else:
        parts=[]
        if not ok(pe):parts.append("pe_ratio")
        if not ok(pb):parts.append("pb_ratio")
        if not ok(ps):parts.append("ps_ratio")
        desc="Invalid: "+", ".join(parts)
    return {"valid":valid,"description":desc}
