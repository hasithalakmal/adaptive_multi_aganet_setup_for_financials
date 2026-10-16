def process(*args):
    if len(args)!=5:
        return {'valid':False,'description':'Expected 5 arguments: four components and total'}
    inv, receiv, other, cash, total=args
    try:
        comp_sum=sum(float(x) for x in (inv,receiv,other,cash))
        total=float(total)
    except Exception as e:
        return {'valid':False,'description':'Non‑numeric input'}
    if abs(comp_sum-total)<1e-6:
        return {'valid':True,'description':'Total matches sum of components'}
    return {'valid':False,'description':f'Total {total} != sum {comp_sum}'}