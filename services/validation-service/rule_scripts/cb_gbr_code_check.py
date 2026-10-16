def process(country_iso):
    valid_codes = {
        'ABW', 'AFG', 'AGO', 'AIA', 'ALB', 'AND', 'ATA', 'ATF', 'ATG', 'AUS',
        'AUT', 'AZE', 'BDI', 'BEL', 'BEN', 'BFA', 'BGR', 'BHR', 'BHS', 'BIH',
        'BLM', 'BLR', 'BLZ', 'BMU', 'BOL', 'BES', 'BTN', 'BRA', 'BRB', 'BRN',
        'BTN', 'BWA', 'CAF', 'CAN', 'CPV', 'CYM', 'CAT', 'PER', 'CHI', 'CHL',
        'CHN', 'CIV', 'CMR', 'CAN', 'SWZ', 'COG', 'COK', 'COL', 'COM', 'KOR',
        'CRI', 'CUB', 'CUW', 'CXR', 'CYM', 'LUX', 'REU', 'CYM', 'CZE',
        'DEU', 'DDI', 'GHA', 'GEO', 'GIB', 'GMB', 'GMB', 'GNB', 'GER', 'GHA',
        'GIB', 'GMB', 'GNB', 'GRC', 'GRD', 'GRL', 'GTM', 'GUY', 'HKG', 'HND',
        'HRV', 'HTI', 'HUN', 'ISL', 'IND', 'IDN', 'IRN', 'IRQ', 'IRL', 'IMN',
        'JAM', 'JPN', 'JOR', 'KAZ', 'KEN', 'KIR', 'PRK', 'KWT', 'KGZ', 'LAO',
        'LSO', 'LVA', 'LBN', 'LBR', 'LBY', 'LIE', 'LTU', 'MYS', 'MDG', 'MWI',
        'MDV', 'MLI', 'MLT', 'MFG', 'MAR', 'MRI', 'MTQ', 'MEX', 'MHL', 'MKD',
        'MAC', 'MNZ', 'MRT', 'MUS', 'MMR', 'NAM', 'NRU', 'NLD', 'NZL', 'NIC',
        'NGA', 'NKI', 'NOR', 'NPL', 'NIU', 'OMN', 'PAK', 'PAN', 'PNG', 'PRI',
        'POL', 'PRT', 'PLW', 'PYF', 'QAT', 'COE', 'CZE', 'ROU', 'RUS', 'RWA',
        'STH', 'BLR', 'SAU', 'SEN', 'SOP', 'SRB', 'SHN', 'SYC', 'SLE', 'SVN',
        'SOF', 'SLB', 'SGP', 'SLO', 'SVK', 'SJM', 'SPM', 'SOX', 'ESW', 'SRL',
        'SSD', 'STV', 'SUR', 'SWE', 'CHE', 'SYR', 'TJK', 'TKM', 'TGA', 'THA',
        'PAP', 'TOG', 'TTO', 'TUN', 'TUR', 'TKM', 'TLS', 'TUV', 'TWN', 'TZA',
        'UKR', 'ARE', 'GBR', 'USA', 'UGA', 'UAU', 'URY', 'UZB', 'VUT', 'VEN',
        'VNM', 'VGB', 'VIJ', 'WLF', 'EMU', 'WST', 'YEM', 'ZAM', 'MBG', 'ZIM',
        'ZMB', 'MTQ', 'MRI', 'MYT', 'MMI', 'MRO', 'MXN', 'NGR', 'NRU', 'NLD',
        'NGA', 'PGK', 'PSE', 'PNG', 'PAL', 'PRK', 'PRT', 'POL', 'QTN', 'SAM',
        'STU', 'STH', 'SHN', 'SLB', 'SOM', 'SEN', 'SVN', 'SLV', 'SLA', 'SLE',
        'SYD', 'SYC', 'TUV', 'TUV', 'TZS', 'THA', 'TUN', 'TAH', 'TOG', 'TJK',
        'TKM', 'TLS', 'TWN', 'TWN', 'UGA', 'UGO', 'UKR', 'UAZ', 'URU', 'USA',
        'UZB', 'VNM', 'VCT', 'VAN', 'VUT', 'VEN', 'VAT', 'WSG', 'WAG', 'WLV',
        'ZMB', 'ZMB', 'YEM', 'ZAF', 'ZMB', 'ZWE', 'ZIM'
    }
    
    if country_iso is None:
        return {"valid": False, "description": "country_iso is None"}
    
    code = str(country_iso).strip().upper()
    if code in valid_codes:
        return {"valid": True, "description": f"'{code}' is a valid ISO 3166-1 alpha-3 country code"}
    else:
        return {"valid": False, "description": f"'{code}' is not a valid ISO 3166-1 alpha-3 country code"}