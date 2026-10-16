def process(*args):
    industry = args[0] if args else None
    valid_codes = {'A01','B02','C03','D04','E05','F06','G07','H08','I09','J10'}
    if isinstance(industry,str) and industry in valid_codes:
        return {'valid':True,'description':'Industry code is accepted.'}
    return {'valid':False,'description':'Industry code is not in the accepted list.'}