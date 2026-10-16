def process(*args):
    prefix='snapshotdb_gcc_financial_data_'
    fname=args[0]
    if isinstance(fname,str) and fname.startswith(prefix):
        return {'valid':True,'description':'Prefix matched'}
    return {'valid':False,'description':'Prefix missing'}