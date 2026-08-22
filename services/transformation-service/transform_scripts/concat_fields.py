def process(*args):
    """Concatenates two field values with a space separator.
    args[0] = field_a, args[1] = field_b
    """
    a = str(args[0]).strip() if args[0] is not None else ""
    b = str(args[1]).strip() if args[1] is not None else ""
    result = f"{a} {b}".strip()
    return {"outputs": {"value": result}}
