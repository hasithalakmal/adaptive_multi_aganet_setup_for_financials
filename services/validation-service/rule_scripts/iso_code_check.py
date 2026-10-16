import re
def process(*args):
    code = args[0] if args else ''
    valid = isinstance(code, str) and re.fullmatch(r'[A-Za-z]{2}', code) is not None
    desc = 'Valid ISO 3166-1 alpha-2 code' if valid else 'Must be exactly 2 alphabetic characters'
    return {'valid': valid, 'description': desc}