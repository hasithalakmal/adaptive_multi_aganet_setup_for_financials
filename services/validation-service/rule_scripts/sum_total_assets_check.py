def process(*args):
    a, b, c = args
    valid = a + b == c
    description = "sum matches" if valid else "sum mismatch: %s + %s != %s" % (a,b,c)
    return {"valid": valid, "description": description}
