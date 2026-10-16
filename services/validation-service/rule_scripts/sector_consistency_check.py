def process(*args):
    sector, sub = args[:2]
    mapping = {
        'Technology': {'Software', 'Hardware', 'AI'},
        'Finance': {'Banking', 'Insurance', 'Investment'},
        'Healthcare': {'Pharma', 'Medical Devices', 'Services'},
        'Energy': {'Oil', 'Gas', 'Renewables'}
    }
    valid = sub in mapping.get(sector, set())
    desc = 'sub_sector matches sector' if valid else f'sub_sector "{sub}" not valid for sector "{sector}"'
    return {"valid": valid, "description": desc}
