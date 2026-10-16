def process(*args):
    rev,cogs,sga,rd=args
    try:
        diff=abs(rev-(cogs+sga+rd))
        valid=diff<1e-6
        desc='Revenue matches sum of COGS, SGA, and RD expense' if valid else f'Expected {cogs+sga+rd} but got {rev}'
    except Exception as e:
        valid=False
        desc=str(e)
    return {'valid':valid,'description':desc}
