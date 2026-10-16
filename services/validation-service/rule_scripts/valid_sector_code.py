import re

def process(*args):
    sector_code=args[0]
    allowed={'A','B','C','D','E'}
    if not isinstance(sector_code,str):
        return{"valid":False,"description":"sector_code must be string"}
    if sector_code in allowed:
        return{"valid":True,"description":"valid sector code"}
    else:
        return{"valid":False,"description":"invalid sector code"}
