def process(gics_sector,gics_sub_industry):
    mapping={
        'Technology':['Software & Services','Semiconductors'],
        'Financials':['Banking','Insurance'],
        'Health Care':['Pharmaceuticals','Biotechnology'],
    }
    sublist=mapping.get(gics_sector)
    if sublist and gics_sub_industry in sublist:
        return {'valid':True,'description':'Match found'}
    if gics_sector in mapping:
        return {'valid':False,'description':'Sub-industry not in sector list'}
    return {'valid':False,'description':'Sector unknown'}