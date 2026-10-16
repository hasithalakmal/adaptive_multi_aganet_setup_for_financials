def process(*args):
    country=args[0]
    valid=False
    desc=''
    if isinstance(country,str) and len(country)==2 and country.isalpha():
        code=country.upper()
        if code in {'US','GB','FR','DE','CA','AU','CN','JP','KR','BR'}:
            valid=True
            desc='Country code is valid'
        else:
            desc='Country code not in allowed list'
    else:
        desc='Country code format invalid'
    return {'valid':valid,'description':desc}
