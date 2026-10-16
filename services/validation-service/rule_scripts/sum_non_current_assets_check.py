import math

def process(*args):
    f,i,r,u,p,ia,o,total = args
    computed = sum([f,i,r,u,p,ia,o])
    valid = math.isclose(computed,total,rel_tol=1e-9)
    return {"valid":valid,"description":"" if valid else f"Expected {computed} but got {total}"}
