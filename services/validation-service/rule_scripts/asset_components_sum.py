def process(fixed, intangible, ro_u, inv_prop, associates, other, total):
    s = sum(v for v in [fixed, intangible, ro_u, inv_prop, associates, other] if v is not None)
    valid = (total is not None) and (abs(s - total) < 0.01)
    diffs = []
    labels = ['Fixed Assets', 'Intangible Assets', 'Right-of-Use Assets', 'Investment Properties', 'Investments in Associates', 'Other Non-Current Assets']
    for l, v in zip(labels, [fixed, intangible, ro_u, inv_prop, associates, other]):
        if v is None:
            diffs.append(f'{l}: missing')
    desc = 'All non-current asset components present and sum matches total' if valid else '; '.join(diffs) if diffs else f'Sum mismatch: components={s}, total={total}'
    return {'valid': valid, 'description': desc}