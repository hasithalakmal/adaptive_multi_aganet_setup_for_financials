def process(capital_expenditure):
    valid = isinstance(capital_expenditure,(int,float)) and capital_expenditure>=0
    description = 'Capital expenditure is non-negative' if valid else 'Capital expenditure must be non-negative'
    return {'valid':valid,'description':description}
