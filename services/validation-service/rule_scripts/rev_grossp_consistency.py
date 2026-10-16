def process(*args):
    rev, grossp = args
    ok = grossp <= rev and grossp >= 0
    desc = 'Valid' if ok else 'grossp exceeds rev or negative'
    return {'valid': ok, 'description': desc}
