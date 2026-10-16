def process(*args):
  if args[0] in ['USD', 'EUR', 'GBP']: return {'valid': True, 'description': ''}
  else: return {'valid': False, 'description': 'Invalid reporting currency'}