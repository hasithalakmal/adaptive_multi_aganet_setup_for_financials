def process(*args):
    pe = args[0] if args else None
    try:
        val = float(pe)
        valid = 0 <= val <= 200
        desc = 'PE ratio within realistic range' if valid else 'PE ratio out of realistic range'
    except (TypeError, ValueError):
        valid = pe in (None, '')
        desc = 'PE ratio missing or empty' if valid else 'PE ratio not a number'
    return {'valid': valid, 'description': desc}
