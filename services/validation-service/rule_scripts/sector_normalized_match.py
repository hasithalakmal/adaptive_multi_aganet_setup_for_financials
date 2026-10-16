def process(sector):
    import re
    sectors = ['Technology','Finance','Healthcare','Energy','Retail','Manufacturing','Telecom','Real Estate','Automotive','Education']
    sector_str = str(sector).strip().capitalize()
    valid = sector_str.lower().replace(' ', '') in [s.lower().replace(' ', '') for s in sectors]
    return {'valid': valid, 'description': 'Sector must be one of: ' + ', '.join(sectors) if not valid else 'Valid sector: ' + sector_str}