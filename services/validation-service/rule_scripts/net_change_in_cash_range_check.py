def process(*args):
    min_value = -1000000
    max_value = 1000000
    if not (min_value <= args[0] <= max_value):
        return {'valid': False, 'description': f'Net change in cash must be between {min_value} and {max_value}'}
    return {'valid': True}