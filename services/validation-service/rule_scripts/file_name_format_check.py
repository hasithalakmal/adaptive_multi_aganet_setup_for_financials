import re

def process(*args):
    name=args[0]
    valid=bool(re.match(r'^[^\s]+_[0-9]{4}(_[0-9]{2}){0,2}\.(csv|xlsx)$',name))
    if not valid:
        desc=f'"{name}" does not match expected pattern (no spaces, date, .csv/.xlsx)'
    else:
        desc='valid'
    return {'valid':valid,'description':desc}
