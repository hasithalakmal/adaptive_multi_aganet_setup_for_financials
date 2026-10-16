def process(*args):
  if len(args[0]) != 3:
    return {'valid': False, 'description': 'Invalid currency code length'}
  if not args[0].isalpha():
    return {'valid': False, 'description': 'Currency code contains non-alpha characters'}
  return {'valid': True, 'description': ''}