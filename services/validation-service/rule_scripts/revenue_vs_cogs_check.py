def process(*args):
    revenue, cost = args
    try:
        rev = float(revenue)
        c = float(cost)
    except (ValueError, TypeError):
        return {'valid': False, 'description': 'non‑numeric value'}
    return {'valid': rev >= c, 'description': 'Revenue >= COGS' if rev >= c else 'Revenue < COGS'}}