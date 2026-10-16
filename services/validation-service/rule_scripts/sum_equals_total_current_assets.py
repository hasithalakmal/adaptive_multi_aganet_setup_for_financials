def process(*args):
    if len(args)!=5:return{'valid':False,'description':'incorrect number of arguments'}
    inv,tr,oc,cash,total=map(float,args)
    s=inv+tr+oc+cash
    ok=abs(s-total)<1e-6
    desc='Sum matches total_current_assets.' if ok else f'Sum {s} does not equal total_current_assets {total}.'
    return{'valid':ok,'description':desc}
