def process(fiscalyearend, reportyear):
    try:
        from datetime import datetime
        from urllib.parse import urlparse
        # Parse fiscalyearend as a URL or date string
        u = urlparse(fiscalyearend)
        if u.netloc:
            fy_year = int(u.netloc.split('_')[1])
        else:
            fy_date = datetime.strptime(fiscalyearend, '%Y-%m-%d')
            fy_year = fy_date.year
        ry = int(reportyear)
        valid = fy_year in (ry, ry + 1)
        desc = f'Fiscal year end {fy_year} within report year {ry} or next.'
        return {'valid': valid, 'description': desc}
    except Exception as e:
        return {'valid': False, 'description': f'Error: {e}'}