def process(*args):
    pe,pb,ps,gm,nm=args
    checks=[
        (pe,0,500,"PE"),
        (pb,0,100,"PB"),
        (ps,0,500,"PS"),
        (gm,-100,100,"GrossMargin%"),
        (nm,-100,100,"NetMargin%")
    ]
    msgs=[]
    for val,lo,hi,name in checks:
        try:
            v=float(val)
            if not (lo<=v<=hi):
                msgs.append(f"{name}={v} out of [{lo},{hi}]")
        except Exception:
            msgs.append(f"{name} not numeric")
    if msgs:
        return {"valid":False,"description":"; ".join(msgs)}
    return {"valid":True,"description":"All ratios within realistic bounds"}