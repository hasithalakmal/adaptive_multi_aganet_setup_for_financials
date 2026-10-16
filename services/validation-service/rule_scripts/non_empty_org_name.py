def process(*args):
    organisation_name = args[0]
    if isinstance(organisation_name, str) and organisation_name.strip():
        return {'valid': True, 'description': 'Organisation name is not empty.'}
    else:
        return {'valid': False, 'description': 'Organisation name must not be empty or whitespace.'}
