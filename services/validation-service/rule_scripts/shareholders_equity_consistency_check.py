def process(*args):
  if args[0] + args[1] == args[2]:
    return {'valid': True, 'description': ''}
  else:
    return {'valid': False, 'description': 'Inconsistent values'}