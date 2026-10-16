def process(company_name):
    valid = bool(company_name and company_name.strip())
    description = 'Company name must not be empty' if not valid else ''
    return {'valid': valid, 'description': description}
