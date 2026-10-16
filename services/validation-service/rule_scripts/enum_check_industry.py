def process(*args):
    allowed = {'Tech','Finance','Healthcare','Retail','Energy','Manufacturing','Education','Transport','Food','Construction'}
    if not args:
        return {'valid': False, 'description': 'No input provided'}
    val = args[0]
    if not isinstance(val, str):
        return {'valid': False, 'description': 'industry_classification must be a string'}
    if val in allowed:
        return {'valid': True, 'description': 'Valid industry classification'}
    return {'valid': False, 'description': f'Invalid industry classification: {val}'}