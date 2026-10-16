def process(*args):
    sector=args[0] if args else None
    allowed={'Technology','Healthcare','Finance','Education','Retail'}
    return{'valid':sector in allowed,'description':f"Sector must be one of {sorted(allowed)}" if sector not in allowed else ""}