import re

COUNTRIES = {
    'united states': 'US', 'united kingdom': 'GB', 'germany': 'DE', 'france': 'FR',
    'spain': 'ES', 'italy': 'IT', 'netherlands': 'NL', 'belgium': 'BE',
    'switzerland': 'CH', 'austria': 'AT', 'canada': 'CA', 'australia': 'AU'
}

def process(country):
    if not country or not isinstance(country, str):
        return {'outputs': {'country': country}}
    c = country.strip().lower()
    if re.fullmatch(r'[a-z]{2}', c):
        return {'outputs': {'country': c.upper()}}
    return {'outputs': {'country': COUNTRIES.get(c, country.strip())}}