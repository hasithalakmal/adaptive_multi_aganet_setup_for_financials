def process(*args):
    total_assets = args[0]
    if isinstance(total_assets, (int, float)) and 100000 <= abs(total_assets) < 100000000:
        return {'outputs': {'rounded_total_assets': round(abs(total_assets) / 1000000)}}
    else:
        return {'valid': False, 'description': 'Invalid total assets'}