import re

def process(*args):
    name = args[0] if args else ''
    pattern = r'^[a-z][a-z0-9_]*$'
    valid = bool(re.match(pattern, name))
    desc = 'valid snake_case column name' if valid else 'invalid column name; must be snake_case starting with a letter'
    return {'valid': valid, 'description': desc}