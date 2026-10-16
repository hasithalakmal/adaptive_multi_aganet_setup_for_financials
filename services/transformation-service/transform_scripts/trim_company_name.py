def process(*args):
    company_name = args[0] if args else ""
    return {"outputs": {"company_name": company_name.strip() if isinstance(company_name, str) else None}}