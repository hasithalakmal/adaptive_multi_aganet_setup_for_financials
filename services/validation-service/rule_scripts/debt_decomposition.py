import re

def process(long_term_debt, short_term_debt, total_liabilities):
    def clean(val):
        if val is None or val == '': return 0.0
        if isinstance(val, (int, float)): return float(val)
        s = str(val).replace(',', '').strip()
        m = re.match(r'^(-?\d+\.?\d*)$', s)
        if not m: return 0.0
        try: return float(m.group(1))
        except ValueError: return 0.0
    ltd = clean(long_term_debt)
    std = clean(short_term_debt)
    tl = clean(total_liabilities)
    total_debt = ltd + std
    is_valid = abs(total_debt - tl) <= max(1, 0.01 * tl)
    return {'valid': is_valid, 'description': f'Long term debt ({ltd}) + short term debt ({std}) = total debt ({total_debt}), checked against total liabilities ({tl}). Match within 1%.'}