def process(*args):
    lt, dt, on, total = args
    try:
        lt = float(lt); dt = float(dt); on = float(on); total = float(total)
        valid = abs((lt + dt + on) - total) < 1e-6
        desc = 'Valid' if valid else f'Sum mismatch: {lt}+{dt}+{on}!={total}'
    except Exception as e:
        valid = False
        desc = f'Invalid input: {e}'
    return {'valid': valid, 'description': desc}
