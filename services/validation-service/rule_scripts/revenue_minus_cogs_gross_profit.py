def process(*args):
    revenue, cogs, gross_profit = args[:3]
    try:
        calculated = revenue - cogs
        valid = abs(calculated - gross_profit) < 1e-6
        return {'valid': valid, 'description': f'Revenue ({revenue}) - COGS ({cogs}) = {calculated}, differs from Gross Profit ({gross_profit})' if not valid else 'Gross Profit matches Revenue minus COGS'}
    except Exception as e:
        return {'valid': False, 'description': f'Error validating: {str(e)}'}