def process(intangible_assets, tangible_assets):
    if intangible_assets > 0 and tangible_assets > 0:
        return {'valid': True, 'description': '√' + str(tangible_assets / intangible_assets)}
    else:
        return {'valid': False, 'description': 'Zero or negative value found'}