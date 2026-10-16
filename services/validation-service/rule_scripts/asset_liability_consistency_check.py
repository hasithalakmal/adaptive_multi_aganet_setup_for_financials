def process(*args):
  if sum(args[:5]) != args[6] + args[7] - args[8] or args[-1] > args[3]:
    return {'valid': False, 'description': 'Inconsistent asset-liability values'}
  else:
    return {'valid': True, 'description': ''}