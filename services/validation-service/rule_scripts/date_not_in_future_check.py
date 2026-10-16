import datetime

def process(*args):
    try:
        fyend = args[0]
        if isinstance(fyend,str):
            date = datetime.datetime.fromisoformat(fyend)
        else:
            date = datetime.datetime.fromtimestamp(fyend)
        now = datetime.datetime.now()
        valid = date <= now
        desc = 'Fiscal year end date is not in the future.' if valid else 'Fiscal year end date is in the future.'
    except Exception as e:
        valid = False
        desc = f'Invalid date format: {e}'
    return {'valid': valid, 'description': desc}
