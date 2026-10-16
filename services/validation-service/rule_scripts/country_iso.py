def process(*args):
    country=args[0]
    valid=False
    if isinstance(country,str) and len(country)==2 and country.isalpha() and country.isupper():
        valid=country in {'US','GB','CA','FR','DE','JP','CN','IN','BR','RU'}
    return {'valid':valid,'description':'ISO alpha-2 code'}