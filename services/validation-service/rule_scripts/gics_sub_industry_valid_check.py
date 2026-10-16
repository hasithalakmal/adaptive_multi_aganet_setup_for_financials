def process(*args):
    sub=args[0]
    sample={'Oil & Gas Exploration','Software—Application','Pharmaceuticals','Banks','Internet Retail','Renewable Energy','Semiconductors','Insurance—Life','Food Retail','Automobile Manufacturers'}
    valid=sub in sample
    desc='Valid GICS sub‑industry' if valid else 'Invalid GICS sub‑industry'
    return {'valid':valid,'description':desc}
