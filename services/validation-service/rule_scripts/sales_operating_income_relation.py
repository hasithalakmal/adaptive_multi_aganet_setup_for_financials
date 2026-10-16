def process(sales, operatingincome):
    valid = True if sales > 0 and operatingincome <= sales else False
    desc = "Operating Income exceeds Sales" if not valid else "Operating Income is within Sales"
    return {"valid": valid, "description": desc}
