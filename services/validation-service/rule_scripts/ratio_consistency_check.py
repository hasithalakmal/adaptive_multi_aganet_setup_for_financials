def process(*args):
    rev,grossp,opinc,netinc,ebitda,eps,ev_ebitda_in,gm_in,om_in,nm_in=args
    def close(a,b,eps=1e-3):return abs(a-b)<=eps
    pe=rev/eps if eps else None
    ev_ebitda=rev/ebitda if ebitda else None
    gm= grossp/rev if rev else None
    om= opinc/rev if rev else None
    nm= netinc/rev if rev else None
    mismatches=[]
    if not close(ev_ebitda,ev_ebitda_in):mismatches.append('ev_ebitda')
    if not close(gm,gm_in):mismatches.append('gm')
    if not close(om,om_in):mismatches.append('om')
    if not close(nm,nm_in):mismatches.append('nm')
    if mismatches:return{'valid':False,'description':'mismatch '+','.join(mismatches)}
    return{'valid':True,'description':'all ratios consistent'}