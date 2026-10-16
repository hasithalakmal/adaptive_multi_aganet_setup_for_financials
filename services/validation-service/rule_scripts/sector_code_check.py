def process(*args):
    sector_code=args[0] if args else None
    valid=False;msg='Invalid sector_code.'
    allowed={'A01','B02','C03','D04','E05'}
    if isinstance(sector_code,str):
        if sector_code in allowed:
            valid=True;msg='Valid sector_code.'
        else:
            try:
                num=int(sector_code)
                if 100<=num<=999:
                    valid=True;msg='Valid numeric sector_code.'
            except Exception:
                pass
    return {'valid':valid,'description':msg}