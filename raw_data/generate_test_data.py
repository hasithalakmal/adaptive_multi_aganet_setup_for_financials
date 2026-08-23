#!/usr/bin/env python3
"""
ESU Financial Data Pipeline — Synthetic Test Data Generator
Generates 47 files across 8 suppliers (CSV, XML, XLSX, PDF, JPEG).
"""

import os
import sys
import time
import random
import argparse
import string
from pathlib import Path
from datetime import datetime, date

import numpy as np
import pandas as pd

# Optional imports (graceful fallback)
try:
    import openpyxl
    from openpyxl import Workbook
    OPENPYXL_AVAILABLE = True
except ImportError:
    OPENPYXL_AVAILABLE = False
    print("WARNING: openpyxl not available. XLSX files will be written as CSV with .xlsx extension.")

try:
    from fpdf import FPDF
    FPDF_AVAILABLE = True
except ImportError:
    FPDF_AVAILABLE = False
    print("WARNING: fpdf2 not available. PDF files will be written as CSV with .pdf extension.")

try:
    from PIL import Image, ImageDraw, ImageFont
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False
    print("WARNING: Pillow not available. JPEG files will be written as CSV with .jpg extension.")

# ─── Seeds ────────────────────────────────────────────────────────────────────
np.random.seed(42)
random.seed(42)

# ─── Base dir ─────────────────────────────────────────────────────────────────
BASE_DIR = Path(__file__).parent
OUT_DIR = BASE_DIR / "generated"

# ─── Sector profiles ──────────────────────────────────────────────────────────
SECTORS = {
    'IT':                     {'gm': (0.50, 0.75), 'ebitda_m': (0.22, 0.40), 'net_m': (0.14, 0.28), 'pe': (22, 45), 'at': (0.5, 0.9)},
    'Financials':             {'gm': (0.55, 0.80), 'ebitda_m': (0.28, 0.48), 'net_m': (0.18, 0.32), 'pe': (10, 18), 'at': (0.04, 0.08)},
    'Healthcare':             {'gm': (0.48, 0.72), 'ebitda_m': (0.16, 0.34), 'net_m': (0.09, 0.22), 'pe': (16, 35), 'at': (0.4, 0.7)},
    'Energy':                 {'gm': (0.20, 0.48), 'ebitda_m': (0.12, 0.32), 'net_m': (0.04, 0.18), 'pe': (8, 20),  'at': (0.3, 0.6)},
    'Consumer Discretionary': {'gm': (0.28, 0.48), 'ebitda_m': (0.08, 0.20), 'net_m': (0.03, 0.12), 'pe': (15, 32), 'at': (0.8, 1.4)},
    'Consumer Staples':       {'gm': (0.28, 0.46), 'ebitda_m': (0.11, 0.22), 'net_m': (0.05, 0.15), 'pe': (18, 28), 'at': (0.7, 1.2)},
    'Industrials':            {'gm': (0.22, 0.40), 'ebitda_m': (0.09, 0.20), 'net_m': (0.04, 0.14), 'pe': (12, 26), 'at': (0.5, 1.0)},
    'Materials':              {'gm': (0.18, 0.38), 'ebitda_m': (0.10, 0.26), 'net_m': (0.04, 0.16), 'pe': (10, 22), 'at': (0.4, 0.8)},
    'Utilities':              {'gm': (0.30, 0.55), 'ebitda_m': (0.28, 0.48), 'net_m': (0.08, 0.18), 'pe': (14, 22), 'at': (0.2, 0.4)},
    'Real Estate':            {'gm': (0.45, 0.68), 'ebitda_m': (0.35, 0.58), 'net_m': (0.10, 0.28), 'pe': (16, 38), 'at': (0.1, 0.2)},
    'Communication Services': {'gm': (0.40, 0.65), 'ebitda_m': (0.20, 0.40), 'net_m': (0.10, 0.26), 'pe': (16, 36), 'at': (0.3, 0.6)},
}
SECTOR_LIST = list(SECTORS.keys())

# SIC codes per sector (approximate mapping)
SIC_CODES = {
    'IT': [7372, 7371, 3674, 3672, 3577],
    'Financials': [6020, 6022, 6311, 6321, 6411],
    'Healthcare': [8011, 8049, 2830, 2836, 8062],
    'Energy': [1311, 1381, 2911, 4911, 4922],
    'Consumer Discretionary': [5311, 5912, 7011, 5812, 5511],
    'Consumer Staples': [2000, 2099, 5411, 5912, 2086],
    'Industrials': [3559, 3714, 4512, 4213, 3489],
    'Materials': [2819, 3317, 1040, 2821, 2600],
    'Utilities': [4911, 4924, 4941, 4953, 4813],
    'Real Estate': [6512, 6552, 6500, 6510, 6531],
    'Communication Services': [4813, 4833, 7812, 4841, 4899],
}

# Year macro multipliers
MACRO = {
    2017: {'IT':1.12,'Financials':1.06,'Energy':1.08,'default':1.05},
    2018: {'IT':1.15,'Financials':1.08,'Energy':1.12,'Utilities':0.95,'Real Estate':0.92,'default':1.05},
    2019: {'IT':1.18,'Healthcare':1.10,'Consumer Staples':1.06,'Industrials':0.96,'Energy':0.92,'default':1.04},
    2020: {'IT':1.22,'Healthcare':1.15,'Energy':0.65,'Consumer Discretionary':0.80,'Financials':0.85,'default':0.95},
    2021: {'Energy':1.45,'Financials':1.18,'IT':1.25,'Consumer Discretionary':1.20,'Materials':1.22,'default':1.12},
    2022: {'Energy':1.38,'Materials':1.15,'IT':0.88,'Real Estate':0.80,'Communication Services':0.82,'default':0.97},
    2023: {'IT':1.20,'Healthcare':1.08,'Utilities':1.05,'Financials':0.92,'default':1.05},
    2024: {'IT':1.15,'Utilities':1.10,'Consumer Staples':1.05,'default':1.07},
}

US_INFLATION = {2017:2.13,2018:2.44,2019:1.81,2020:1.23,2021:4.70,2022:8.00,2023:4.12,2024:3.40}

# Sub-sectors (simplified)
SUB_SECTORS = {
    'IT': ['Software','Semiconductors','IT Services','Hardware','Cloud Computing'],
    'Financials': ['Banking','Insurance','Asset Management','Investment Banking','Fintech'],
    'Healthcare': ['Pharmaceuticals','Biotechnology','Medical Devices','Healthcare Services','Diagnostics'],
    'Energy': ['Oil & Gas','Renewables','Pipeline','Refining','Coal'],
    'Consumer Discretionary': ['Retail','Automotive','Hotels','Restaurants','Apparel'],
    'Consumer Staples': ['Food & Beverage','Tobacco','Household Products','Personal Care','Supermarkets'],
    'Industrials': ['Aerospace','Defense','Machinery','Construction','Logistics'],
    'Materials': ['Chemicals','Mining','Steel','Paper','Plastics'],
    'Utilities': ['Electric','Gas','Water','Multi-Utility','Renewable'],
    'Real Estate': ['REIT','Commercial','Residential','Industrial','Retail REIT'],
    'Communication Services': ['Telecom','Media','Entertainment','Internet','Advertising'],
}

# Country pools
COUNTRIES_US_HEAVY = ['US']*45 + ['UK']*10 + ['Canada']*8 + ['Germany']*6 + ['France']*5 + ['Japan']*4 + ['China']*3 + ['Australia']*3 + ['Switzerland']*2 + ['Netherlands']*2 + ['Sweden']*2 + ['South Korea']*2 + ['India']*2 + ['Brazil']*1 + ['Italy']*1 + ['Spain']*1 + ['Denmark']*1 + ['Norway']*1
COUNTRIES_EUROPE = ['Germany','France','UK','Netherlands','Switzerland','Sweden','Italy','Spain','Belgium','Denmark','Norway','Finland','Austria','Poland','Portugal','Czech Republic','Hungary','Romania','Greece','Ireland']
COUNTRIES_APAC = ['Japan','China','Australia','South Korea','India','Singapore','Hong Kong','Taiwan','Indonesia','Malaysia','Thailand','Philippines','Vietnam','New Zealand','Bangladesh']
COUNTRIES_GCC = ['UAE','Saudi Arabia','Kuwait','Qatar','Bahrain','Oman']
COUNTRIES_EMERGING = ['Brazil','Mexico','India','Indonesia','South Africa','Turkey','Egypt','Argentina','Colombia','Peru','Nigeria','Kenya','Vietnam','Bangladesh','Pakistan']

EXCHANGES = ['NYSE']*40 + ['NASDAQ']*35 + ['LSE']*10 + ['TSX']*5 + ['ASX']*3 + ['TSE']*3 + ['HKEX']*2 + ['Euronext']*2
INDEX_POOL = ['S&P500','FTSE100','DAX','CAC40','NIKKEI225','ASX200']

# Name generation components
WORD1 = ['ALPHA','BETA','GAMMA','DELTA','EPSILON','ZETA','ETA','THETA','IOTA','KAPPA',
         'LAMBDA','MU','NU','XI','OMICRON','PI','RHO','SIGMA','TAU','UPSILON',
         'PHI','CHI','PSI','OMEGA','APEX','VEGA','NOVA','ORION','LYRA','CETUS',
         'DENEB','RIGEL','SIRIUS','ALTAIR','VELA','PAVO','GRUS','AQUA','TERRA','SOLAR',
         'LUNAR','STELLAR','COSMIC','ZENITH','NADIR','POLAR','ARCTIC','TROPIC','EQUIN',
         'BOREAL','AUSTRAL','MERIDIAN','CARDINAL','AXIAL','FOCAL','VECTOR','NEXUS',
         'VERTEX','MATRIX','PRIME','ULTRA','MACRO','MICRO','META','HYPER','SUPER',
         'INTER','TRANS','MULTI','OMNI','POLY','MONO','BI','TRI','QUAD','PENTA',
         'HEXA','HEPTA','OCTA','NONA','DECA','CENT','MILLI','KILO','MEGA','GIGA',
         'TERA','PETA','EXA','ZETTA','YOTTA','AZURE','COBALT','CORAL','CRIMSON','CYAN',
         'EBONY','FERN','GOLDEN','IVORY','JADE','LAPIS','MAUVE','ONYX','OPAL','PEARL',
         'RUBY','SABLE','TEAL','UMBER','VIRID','AMBER','BRONZE','CHROME','COPPER','SILVER',
         'ATLAS','TITAN','ZEUS','ARES','HERA','ATHENA','APOLLO','HERMES','POSEIDON','DEMETER',
         'PERSEPHONE','DIONYSUS','HEPHAESTUS','ARTEMIS','APHRODITE','EROS','HADES','PERSES',
         'CRONUS','URANUS','GAIA','CHAOS','EREBUS','NYX','HEMERA','AETHER','TARTARUS','PONTUS',
         'THALASSA','NEREIDS','TRITON','PROTEUS','NEREUS','PHORCYS','CETO','GLAUCUS','AEOLUS',
         'IRIS','NIKE','NEMESIS','TYCHE','ANANKE','ERIS','HESTIA','SELENE','HELIOS','HECATE',
         'HYPERION','IAPETUS','COEUS','CRIUS','MNEMOSYNE','PHOEBE','TETHYS','OCEANUS','THEMIS',
         'RHEA','PROMETHEUS','EPIMETHEUS','ATLAS','MENOETIUS','CALYPSO','CIRCE','MEDEA',
         'HECUBA','CASSANDRA','ANDROMACHE','ELECTRA','ANTIGONE','ISMENE','CHRYSOTHEMIS',
         'IPHIGENIA','HERMIONE','ORESTES','PYLADES','ACHILLES','PATROCLUS','AJAX','DIOMEDES',
         'ODYSSEUS','PENELOPE','TELEMACHUS','LAERTES','ANTINOUS','EURYMACHUS','AMPHINOMUS',
         'EUMAEUS','PHILOETIUS','MELANTHIUS','MELANTHO','EURYCLEIA','NAUSICAA','ALCINOUS',
         'ARETE','CALYPSO','CIRCE','SCYLLA','CHARYBDIS','POLYPHEMUS','CYCLOPES','LAESTRYGONES',
         'LOTUS','SIRENS','HELIOS','HYPERION','THRINACIA','AEOLUS','HERMES','ATHENA',
         'POSEIDON','ZEUS','HERA','APHRODITE','ARES','APOLLO','ARTEMIS','HERMES','HEPHAESTUS',
         'DEMETER','PERSEPHONE','DIONYSUS','HADES','CERBERUS','CHARON','RHADAMANTHUS','MINOS']

WORD2 = ['CORE','PRIME','TECH','DATA','LINK','NET','WAVE','PULSE','SYNC','FLOW',
         'BRIDGE','POINT','GATE','MARK','STAR','EDGE','HUB','NODE','PATH','STREAM',
         'FORGE','CRAFT','BUILD','WORKS','LABS','GROUP','PARTNER','VENTURE','CAPITAL','ASSET',
         'FUND','TRUST','BANK','TRADE','MARKET','EXCHANGE','INVEST','WEALTH','EQUITY','CREDIT',
         'LOAN','BOND','YIELD','RETURN','PROFIT','GAIN','VALUE','GROWTH','SCALE','REACH',
         'GLOBAL','LOCAL','REGIONAL','NATIONAL','INTERNATIONAL','CONTINENTAL','OCEANIC',
         'SYSTEMS','SOLUTIONS','SERVICES','TECHNOLOGIES','PLATFORMS','NETWORKS','INTELLIGENCE',
         'ANALYTICS','METRICS','DYNAMICS','STRATEGIES','CONSULTANTS','ADVISORS','PARTNERS',
         'HOLDINGS','VENTURES','ENTERPRISES','CORPORATION','LIMITED','INCORPORATED',
         'FOUNDATION','INSTITUTE','ACADEMY','UNIVERSITY','RESEARCH','DEVELOPMENT','INNOVATION',
         'DISCOVERY','INVENTION','CREATION','DESIGN','ENGINEERING','MANUFACTURING','PRODUCTION',
         'OPERATIONS','LOGISTICS','DISTRIBUTION','SUPPLY','DEMAND','CHAIN','PROCESS','SYSTEM',
         'CONTROL','MANAGEMENT','ADMINISTRATION','GOVERNANCE','COMPLIANCE','REGULATORY',
         'LEGAL','FINANCIAL','ACCOUNTING','AUDIT','RISK','SECURITY','PRIVACY','SAFETY',
         'HEALTH','WELLNESS','FITNESS','NUTRITION','MEDICAL','PHARMACEUTICAL','BIOTECH',
         'GENOMICS','PROTEOMICS','METABOLOMICS','BIOINFORMATICS','COMPUTATIONAL','DIGITAL',
         'VIRTUAL','AUGMENTED','MIXED','EXTENDED','IMMERSIVE','INTERACTIVE','RESPONSIVE',
         'ADAPTIVE','INTELLIGENT','AUTONOMOUS','AUTOMATED','ROBOTIC','MECHANICAL','ELECTRICAL',
         'ELECTRONIC','OPTICAL','QUANTUM','NANO','MICRO','MACRO','MEGA','GIGA','TERA']

SUFFIXES = ['Corp','Inc','Ltd','Group','Holdings','Technologies','Industries','Services','Capital','Partners']

# Currency FX rates to USD (approximate)
FX_RATES = {
    'USD': 1.0, 'EUR': 0.92, 'GBP': 0.79, 'CAD': 1.36, 'AUD': 1.53,
    'JPY': 150.0, 'CNY': 7.3, 'KRW': 1350.0, 'INR': 83.0, 'SGD': 1.35,
    'HKD': 7.82, 'TWD': 31.5, 'BRL': 5.0, 'MXN': 17.0, 'IDR': 15600.0,
    'ZAR': 18.5, 'TRY': 30.0, 'EGP': 30.0, 'AED': 3.67, 'SAR': 3.75,
    'KWD': 0.31, 'QAR': 3.64, 'BHD': 0.38, 'OMR': 0.38,
}

APAC_CURRENCY_MAP = {
    'Japan': ('JPY', 150.0), 'China': ('CNY', 7.3), 'South Korea': ('KRW', 1350.0),
    'Australia': ('AUD', 1.53), 'India': ('INR', 83.0), 'Singapore': ('SGD', 1.35),
    'Hong Kong': ('HKD', 7.82), 'Taiwan': ('TWD', 31.5), 'Indonesia': ('IDR', 15600.0),
    'Malaysia': ('MYR', 4.7), 'Thailand': ('THB', 35.0), 'Philippines': ('PHP', 56.0),
    'Vietnam': ('VND', 24000.0), 'New Zealand': ('NZD', 1.63), 'Bangladesh': ('BDT', 110.0),
}

EMERGING_CURRENCY_MAP = {
    'Brazil': ('BRL', 5.0), 'Mexico': ('MXN', 17.0), 'India': ('INR', 83.0),
    'Indonesia': ('IDR', 15600.0), 'South Africa': ('ZAR', 18.5), 'Turkey': ('TRY', 30.0),
    'Egypt': ('EGP', 30.0),
}

GCC_CURRENCY_MAP = {
    'UAE': ('AED', 3.67), 'Saudi Arabia': ('SAR', 3.75), 'Kuwait': ('KWD', 0.31),
    'Qatar': ('QAR', 3.64), 'Bahrain': ('BHD', 0.38), 'Oman': ('OMR', 0.38),
}

# ─── Tier definitions ─────────────────────────────────────────────────────────
TIERS = {
    'mega':  {'n': 50,       'rev_low': 200000,  'rev_high': 2000000},
    'large': {'n': 500,      'rev_low': 5000,    'rev_high': 200000},
    'mid':   {'n': 2000,     'rev_low': 500,     'rev_high': 5000},
    'small': {'n': 10000,    'rev_low': 50,      'rev_high': 500},
    'micro': {'n': 100000,   'rev_low': 5,       'rev_high': 50},
    'nano':  {'n': 1000000,  'rev_low': 0.5,     'rev_high': 5},
}

# ─── Master pool (lazily built) ───────────────────────────────────────────────
_MASTER_POOL = None

def _rng(seed_offset=0):
    return np.random.default_rng(42 + seed_offset)

def generate_tickers(n, existing=None, rng=None):
    """Generate n unique tickers (3-5 uppercase letters)."""
    if rng is None:
        rng = np.random.default_rng(99)
    if existing is None:
        existing = set()
    tickers = []
    chars = list(string.ascii_uppercase)
    attempts = 0
    while len(tickers) < n:
        length = rng.integers(3, 6)
        t = ''.join(rng.choice(chars, size=int(length)))
        if t not in existing:
            existing.add(t)
            tickers.append(t)
        attempts += 1
        if attempts > n * 20:
            # fallback: append numeric suffix
            base = ''.join(rng.choice(chars, size=3))
            t = base + str(len(tickers))
            existing.add(t)
            tickers.append(t)
    return tickers

def make_company_names(n, rng):
    """Generate n synthetic company names."""
    w1 = [WORD1[i % len(WORD1)] for i in range(n)]
    w2 = [WORD2[i % len(WORD2)] for i in range(n)]
    suf = [SUFFIXES[i % len(SUFFIXES)] for i in range(n)]
    # Add some variety
    idx = rng.integers(0, len(WORD1), size=n)
    idx2 = rng.integers(0, len(WORD2), size=n)
    idx3 = rng.integers(0, len(SUFFIXES), size=n)
    names = [f"{WORD1[i]} {WORD2[j]} {SUFFIXES[k]}" for i, j, k in zip(idx, idx2, idx3)]
    return names

def build_master_pool():
    """Build the full company master pool (~1.1M companies)."""
    global _MASTER_POOL
    if _MASTER_POOL is not None:
        return _MASTER_POOL

    print("Building master company pool (this may take a moment)...")
    rng = np.random.default_rng(1)
    records = []
    ticker_set = set()
    company_id = 0

    for tier_name, tier_info in TIERS.items():
        n = tier_info['n']
        tickers = generate_tickers(n, ticker_set, rng)
        names = make_company_names(n, rng)
        sectors = [SECTOR_LIST[int(i) % len(SECTOR_LIST)] for i in rng.integers(0, len(SECTOR_LIST), size=n)]
        countries_pool = COUNTRIES_US_HEAVY
        countries = [countries_pool[int(i) % len(countries_pool)] for i in rng.integers(0, len(countries_pool), size=n)]
        exchanges = [EXCHANGES[int(i) % len(EXCHANGES)] for i in rng.integers(0, len(EXCHANGES), size=n)]
        base_revs = rng.uniform(tier_info['rev_low'], tier_info['rev_high'], size=n)

        for i in range(n):
            sector = sectors[i]
            sub_list = SUB_SECTORS.get(sector, ['General'])
            sub = sub_list[int(rng.integers(0, len(sub_list)))]
            records.append({
                'company_id': company_id,
                'ticker': tickers[i],
                'company_name': names[i],
                'exchange': exchanges[i],
                'sector': sector,
                'sub_sector': sub,
                'country': countries[i],
                'tier': tier_name,
                'base_revenue_usd_m': float(base_revs[i]),
                'shares_outstanding_m': float(rng.uniform(50, 5000)),
            })
            company_id += 1

    _MASTER_POOL = pd.DataFrame(records)
    print(f"  Master pool: {len(_MASTER_POOL):,} companies")
    return _MASTER_POOL

def get_macro_mult(sector, year):
    macro = MACRO.get(year, {'default': 1.0})
    return macro.get(sector, macro.get('default', 1.0))

def generate_financials(df, year, rng):
    """
    Vectorized financial statement generation.
    df must have: sector, base_revenue_usd_m, shares_outstanding_m
    Returns df with all financial fields added.
    """
    n = len(df)
    sectors = df['sector'].values

    # Pre-extract sector params for each row
    gm_low  = np.array([SECTORS[s]['gm'][0]      for s in sectors])
    gm_high = np.array([SECTORS[s]['gm'][1]      for s in sectors])
    em_low  = np.array([SECTORS[s]['ebitda_m'][0] for s in sectors])
    em_high = np.array([SECTORS[s]['ebitda_m'][1] for s in sectors])
    nm_low  = np.array([SECTORS[s]['net_m'][0]    for s in sectors])
    nm_high = np.array([SECTORS[s]['net_m'][1]    for s in sectors])
    pe_low  = np.array([SECTORS[s]['pe'][0]       for s in sectors])
    pe_high = np.array([SECTORS[s]['pe'][1]       for s in sectors])
    at_low  = np.array([SECTORS[s]['at'][0]       for s in sectors])
    at_high = np.array([SECTORS[s]['at'][1]       for s in sectors])
    macro_m = np.array([get_macro_mult(s, year)   for s in sectors])

    noise = rng.uniform(0.85, 1.15, size=n)
    revenue = df['base_revenue_usd_m'].values * macro_m * noise

    gm_rate    = rng.uniform(0, 1, size=n) * (gm_high - gm_low) + gm_low
    ebitda_m   = rng.uniform(0, 1, size=n) * (em_high - em_low) + em_low
    net_m_rate = rng.uniform(0, 1, size=n) * (nm_high - nm_low) + nm_low

    gross_profit = revenue * gm_rate
    cogs         = revenue - gross_profit
    ebitda       = revenue * ebitda_m
    d_and_a      = ebitda * rng.uniform(0.05, 0.15, size=n)
    ebit         = ebitda - d_and_a

    # Balance sheet
    asset_turnover    = rng.uniform(0, 1, size=n) * (at_high - at_low) + at_low
    # Prevent division by zero
    asset_turnover = np.where(asset_turnover < 1e-6, 1e-6, asset_turnover)
    total_assets      = revenue / asset_turnover
    equity_mult       = rng.uniform(1.5, 5.0, size=n)
    total_equity      = total_assets / equity_mult
    total_liabilities = total_assets - total_equity
    total_debt        = total_liabilities * rng.uniform(0.4, 0.8, size=n)
    current_assets    = total_assets * rng.uniform(0.3, 0.6, size=n)
    current_liab      = total_liabilities * rng.uniform(0.3, 0.6, size=n)
    cash              = current_assets * rng.uniform(0.15, 0.45, size=n)

    interest_exp = total_debt * rng.uniform(0.03, 0.07, size=n)
    pretax       = ebit - interest_exp
    tax_rate     = rng.uniform(0.15, 0.30, size=n)
    tax          = np.maximum(pretax * tax_rate, 0)
    net_income   = pretax - tax

    # Apply some struggling / growth star dynamics via yoy multiplier
    cat = rng.uniform(0, 1, size=n)
    yoy = np.where(cat < 0.10, rng.uniform(1.2, 2.5, size=n),
          np.where(cat < 0.30, rng.uniform(0.6, 0.95, size=n),
                               rng.uniform(0.65, 1.40, size=n)))
    revenue     = revenue * yoy
    gross_profit = gross_profit * yoy
    cogs         = cogs * yoy
    ebitda       = ebitda * yoy
    net_income   = net_income * yoy

    # Ensure some companies are loss-making (realistic)
    loss_mask = cat < 0.10  # ~10% struggling
    net_income = np.where(loss_mask & (net_income > 0), -net_income * rng.uniform(0.1, 0.5, size=n), net_income)

    # Market cap
    pe_ratio = rng.uniform(0, 1, size=n) * (pe_high - pe_low) + pe_low
    mktcap_profit = net_income * pe_ratio
    mktcap_rev    = revenue * rng.uniform(0.3, 1.5, size=n)
    market_cap    = np.where(net_income > 0, mktcap_profit, mktcap_rev)
    market_cap    = np.abs(market_cap)

    # Cash flow
    working_cap_chg = revenue * rng.uniform(-0.05, 0.05, size=n)
    capex_rate      = np.where(
        np.isin(sectors, ['Energy','Utilities','Real Estate','Materials']),
        rng.uniform(0.06, 0.12, size=n),
        rng.uniform(0.02, 0.07, size=n)
    )
    capex           = revenue * capex_rate
    d_and_a_cf      = d_and_a * yoy  # scale d&a with yoy too
    operating_cf    = net_income + d_and_a_cf + working_cap_chg
    # 2% of companies: major acquisition (10× capex)
    acq_mask        = rng.uniform(0, 1, size=n) < 0.02
    acquisitions    = np.where(acq_mask, capex * 10, 0)
    investing_cf    = -(capex + acquisitions)
    dividends       = np.where(net_income > 0, net_income * rng.uniform(0.0, 0.4, size=n), 0)
    buybacks        = np.where(net_income > 0, net_income * rng.uniform(0.0, 0.2, size=n), 0)
    financing_cf    = -(dividends + buybacks)

    shares = df['shares_outstanding_m'].values
    eps    = net_income / np.where(shares > 0, shares, 1.0)
    fcf_per_share   = (operating_cf - capex) / np.where(shares > 0, shares, 1.0)
    current_ratio   = current_assets / np.where(current_liab > 0, current_liab, 1.0)
    de_ratio        = total_debt    / np.where(total_equity > 0, total_equity, 1.0)
    roe             = net_income / np.where(total_equity > 0, total_equity, 1.0) * 100
    roa             = net_income / np.where(total_assets > 0, total_assets, 1.0) * 100
    net_margin      = net_income / np.where(revenue > 0, revenue, 1.0) * 100
    ebitda_margin   = ebitda / np.where(revenue > 0, revenue, 1.0) * 100

    sga             = revenue * rng.uniform(0.05, 0.20, size=n)
    rnd             = np.where(np.isin(sectors, ['IT','Healthcare','Pharmaceuticals']),
                               revenue * rng.uniform(0.05, 0.15, size=n),
                               revenue * rng.uniform(0.00, 0.03, size=n))
    operating_inc   = ebit
    dividends_ps    = dividends / np.where(shares > 0, shares, 1.0)
    payout_ratio    = dividends / np.where(net_income > 0, net_income, 1.0) * 100
    payout_ratio    = np.where(net_income <= 0, 0, payout_ratio)
    pe_out          = np.where(net_income > 0, market_cap / np.where(net_income > 0, net_income, 1.0), np.nan)
    ev_ebitda       = (market_cap + total_debt - cash) / np.where(ebitda > 0, ebitda, 1.0)
    inventory       = current_assets * rng.uniform(0.1, 0.35, size=n)
    receivables     = current_assets * rng.uniform(0.15, 0.40, size=n)
    lt_debt         = total_debt * rng.uniform(0.5, 0.85, size=n)
    st_debt         = total_debt - lt_debt
    retained_earnings = total_equity * rng.uniform(0.3, 0.7, size=n)
    minority_interest = total_equity * rng.uniform(0.0, 0.05, size=n)
    intangible_assets = total_assets * rng.uniform(0.05, 0.25, size=n)
    tangible_assets   = total_assets - intangible_assets
    other_non_curr    = total_assets * rng.uniform(0.01, 0.10, size=n)
    rou_assets        = total_assets * rng.uniform(0.01, 0.08, size=n)
    inv_props         = np.where(np.isin(sectors, ['Real Estate']), total_assets * rng.uniform(0.1, 0.5, size=n), 0)
    assoc_invest      = total_assets * rng.uniform(0.00, 0.05, size=n)
    total_non_curr_a  = total_assets - current_assets
    total_non_curr_l  = total_liabilities - current_liab
    def_tax_l         = total_non_curr_l * rng.uniform(0.0, 0.10, size=n)
    other_non_curr_l  = total_non_curr_l - def_tax_l
    trade_rec         = receivables
    inventories       = inventory
    other_curr_a      = current_assets - cash - trade_rec - inventories
    other_curr_a      = np.maximum(other_curr_a, 0)
    trade_pay         = current_liab * rng.uniform(0.2, 0.5, size=n)
    other_curr_l      = current_liab - trade_pay - st_debt
    other_curr_l      = np.maximum(other_curr_l, 0)
    fx_rate_usd       = np.ones(n)  # default USD
    esg_score         = rng.uniform(30, 95, size=n)
    employees         = (revenue / rng.uniform(0.1, 2.0, size=n) * 10).astype(int)
    employees         = np.clip(employees, 5, 2000000)
    gross_margin_pct  = gm_rate * 100
    net_margin_pct    = net_margin
    roi               = (net_income / np.where(total_equity + total_debt > 0, total_equity + total_debt, 1.0)) * 100
    rote              = roe  # simplified Return on Tangible Equity

    return {
        'year': year,
        'market_cap_usd_m': np.round(market_cap, 2),
        'revenue_usd_m': np.round(revenue, 2),
        'cogs_usd_m': np.round(cogs, 2),
        'gross_profit_usd_m': np.round(gross_profit, 2),
        'sga_usd_m': np.round(sga, 2),
        'rnd_usd_m': np.round(rnd, 2),
        'operating_inc_usd_m': np.round(operating_inc, 2),
        'ebitda_usd_m': np.round(ebitda, 2),
        'd_and_a_usd_m': np.round(d_and_a, 2),
        'interest_exp_usd_m': np.round(interest_exp, 2),
        'pretax_usd_m': np.round(pretax, 2),
        'tax_usd_m': np.round(tax, 2),
        'net_income_usd_m': np.round(net_income, 2),
        'eps_basic': np.round(eps, 4),
        'eps_diluted': np.round(eps * rng.uniform(0.95, 1.00, size=n), 4),
        'dividends_ps': np.round(dividends_ps, 4),
        'shares_m': np.round(shares, 2),
        'total_assets_usd_m': np.round(total_assets, 2),
        'current_assets_usd_m': np.round(current_assets, 2),
        'cash_usd_m': np.round(cash, 2),
        'inventory_usd_m': np.round(inventory, 2),
        'receivables_usd_m': np.round(receivables, 2),
        'intangible_assets_usd_m': np.round(intangible_assets, 2),
        'tangible_assets_usd_m': np.round(tangible_assets, 2),
        'other_non_curr_a_usd_m': np.round(other_non_curr, 2),
        'rou_assets_usd_m': np.round(rou_assets, 2),
        'inv_props_usd_m': np.round(inv_props, 2),
        'assoc_invest_usd_m': np.round(assoc_invest, 2),
        'total_non_curr_a_usd_m': np.round(total_non_curr_a, 2),
        'total_liabilities_usd_m': np.round(total_liabilities, 2),
        'current_liab_usd_m': np.round(current_liab, 2),
        'lt_debt_usd_m': np.round(lt_debt, 2),
        'st_debt_usd_m': np.round(st_debt, 2),
        'total_debt_usd_m': np.round(total_debt, 2),
        'trade_pay_usd_m': np.round(trade_pay, 2),
        'other_curr_l_usd_m': np.round(other_curr_l, 2),
        'def_tax_l_usd_m': np.round(def_tax_l, 2),
        'other_non_curr_l_usd_m': np.round(other_non_curr_l, 2),
        'total_non_curr_l_usd_m': np.round(total_non_curr_l, 2),
        'total_equity_usd_m': np.round(total_equity, 2),
        'retained_earnings_usd_m': np.round(retained_earnings, 2),
        'minority_interest_usd_m': np.round(minority_interest, 2),
        'operating_cf_usd_m': np.round(operating_cf, 2),
        'investing_cf_usd_m': np.round(investing_cf, 2),
        'financing_cf_usd_m': np.round(financing_cf, 2),
        'capex_usd_m': np.round(capex, 2),
        'fcf_usd_m': np.round(operating_cf - capex, 2),
        'fcf_per_share': np.round(fcf_per_share, 4),
        'current_ratio': np.round(current_ratio, 4),
        'de_ratio': np.round(de_ratio, 4),
        'roe_pct': np.round(roe, 4),
        'roa_pct': np.round(roa, 4),
        'roi_pct': np.round(roi, 4),
        'net_margin_pct': np.round(net_margin_pct, 4),
        'gross_margin_pct': np.round(gross_margin_pct, 4),
        'ebitda_margin_pct': np.round(ebitda_margin, 4),
        'pe_ratio': np.round(pe_out, 2),
        'ev_ebitda': np.round(ev_ebitda, 2),
        'payout_ratio': np.round(payout_ratio, 2),
        'pb_ratio': np.round(market_cap / np.where(total_equity > 0, total_equity, 1.0), 2),
        'ps_ratio': np.round(market_cap / np.where(revenue > 0, revenue, 1.0), 2),
        'esg_score': np.round(esg_score, 1),
        'employees': employees,
        'fx_rate': fx_rate_usd,
        # raw fields for downstream
        '_dividends': dividends,
    }

def pick_active_companies(pool, target_n, rng, prev_active_ids=None):
    """
    Select target_n companies from pool, simulating YoY churn.
    Returns array of company_ids.
    """
    all_ids = pool['company_id'].values

    if prev_active_ids is None:
        # First year: random selection
        idx = rng.choice(len(all_ids), size=min(target_n, len(all_ids)), replace=False)
        return all_ids[idx]

    # Churn: remove 10%, add 10%
    n_remove = max(1, int(len(prev_active_ids) * 0.10))
    remove_idx = rng.choice(len(prev_active_ids), size=n_remove, replace=False)
    survivors = np.delete(prev_active_ids, remove_idx)

    # Pool of companies not currently active
    active_set = set(survivors.tolist())
    inactive = all_ids[~np.isin(all_ids, list(active_set))]

    n_add = target_n - len(survivors)
    if n_add > 0 and len(inactive) > 0:
        n_add = min(n_add, len(inactive))
        new_ids = inactive[rng.choice(len(inactive), size=n_add, replace=False)]
        active_ids = np.concatenate([survivors, new_ids])
    else:
        active_ids = survivors[:target_n]

    return active_ids

# ─── Error injection helpers ──────────────────────────────────────────────────

def inject_scientific_notation(series, rate, rng):
    mask = rng.uniform(0, 1, size=len(series)) < rate
    def to_sci(v):
        try:
            return f"{float(v):.2e}"
        except:
            return v
    result = series.astype(object).copy()
    result[mask] = series[mask].apply(to_sci)
    return result

def inject_null(series, rate, rng):
    mask = rng.uniform(0, 1, size=len(series)) < rate
    result = series.astype(object).copy()
    result[mask] = None
    return result

def inject_currency_symbol(series, rate, rng):
    mask = rng.uniform(0, 1, size=len(series)) < rate
    def add_sym(v):
        try:
            return f"${float(v):,.0f}"
        except:
            return v
    result = series.astype(object).copy()
    result[mask] = series[mask].apply(add_sym)
    return result

def inject_comma_format(series, rate, rng):
    mask = rng.uniform(0, 1, size=len(series)) < rate
    def add_comma(v):
        try:
            return f"{float(v):,.0f}"
        except:
            return v
    result = series.astype(object).copy()
    result[mask] = series[mask].apply(add_comma)
    return result

def inject_duplicate_rows(df, rate, rng):
    n = len(df)
    n_dup = int(n * rate)
    if n_dup == 0:
        return df
    dup_idx = rng.choice(n, size=n_dup, replace=False)
    dups = df.iloc[dup_idx].copy()
    # Slightly alter market_cap
    if 'market_cap_usd_m' in dups.columns:
        dups['market_cap_usd_m'] = dups['market_cap_usd_m'] * rng.uniform(0.98, 1.02, size=len(dups))
    return pd.concat([df, dups], ignore_index=True)

def inject_bs_broken(df, col_equity, col_assets, col_liab, rate, rng):
    mask = rng.uniform(0, 1, size=len(df)) < rate
    noise = rng.uniform(1000, 5000, size=mask.sum())
    df = df.copy()
    df.loc[mask, col_equity] = (df.loc[mask, col_assets].values - df.loc[mask, col_liab].values + noise)
    return df

def inject_bracket_negatives(series, rate, rng):
    mask = (rng.uniform(0, 1, size=len(series)) < rate) & (series < 0)
    result = series.astype(object).copy()
    result[mask] = series[mask].apply(lambda v: f"({abs(v):.2f})")
    return result

def inject_pct_sign(series, rate, rng):
    mask = rng.uniform(0, 1, size=len(series)) < rate
    result = series.astype(object).copy()
    result[mask] = series[mask].apply(lambda v: f"{v:.1f}%")
    return result

def inject_na_text(series, rate, rng):
    mask = rng.uniform(0, 1, size=len(series)) < rate
    result = series.astype(object).copy()
    result[mask] = "N/A"
    return result

def inject_fy_year_format(series, rate, rng):
    mask = rng.uniform(0, 1, size=len(series)) < rate
    result = series.astype(object).copy()
    result[mask] = series[mask].apply(lambda v: f"FY{int(v)}")
    return result

def inject_ocr_misread(df, col_list, rate, rng):
    """Replace digits with OCR-like misreads in string representation."""
    df = df.copy()
    for col in col_list:
        if col not in df.columns:
            continue
        mask = rng.uniform(0, 1, size=len(df)) < rate
        ocr_map = str.maketrans({'0': 'O', '1': 'l'})
        df.loc[mask, col] = df.loc[mask, col].astype(str).apply(lambda v: v.translate(ocr_map))
    return df

def inject_ocr_misread_numeric(series, rate, rng):
    """OCR misread in numeric fields (stored as string)."""
    mask = rng.uniform(0, 1, size=len(series)) < rate
    ocr_map = {'0': 'O', '5': 'S', '1': 'l'}
    def corrupt(v):
        s = str(v)
        out = []
        for c in s:
            out.append(ocr_map.get(c, c))
        return ''.join(out)
    result = series.astype(str).copy()
    result[mask] = series[mask].astype(str).apply(corrupt)
    return result

def inject_comma_decimal(series, rate, rng):
    """Use comma as decimal separator."""
    mask = rng.uniform(0, 1, size=len(series)) < rate
    result = series.astype(object).copy()
    result[mask] = series[mask].apply(lambda v: f"{v:.3f}".replace('.', ','))
    return result

def inject_partial_null(df, cols, rate, rng):
    """Set 1-2 random fields to empty string."""
    df = df.copy()
    mask_rows = rng.uniform(0, 1, size=len(df)) < rate
    idx = np.where(mask_rows)[0]
    for i in idx:
        n_null = rng.integers(1, 3)
        null_cols = rng.choice(cols, size=int(n_null), replace=False)
        for c in null_cols:
            df.at[df.index[i], c] = ''
    return df

# ─── File size helper ─────────────────────────────────────────────────────────

def human_size(path):
    try:
        size = os.path.getsize(path)
        for unit in ['B','KB','MB','GB']:
            if size < 1024:
                return f"{size:.1f} {unit}"
            size /= 1024
        return f"{size:.1f} TB"
    except:
        return "?"

# ─── Summary tracker ──────────────────────────────────────────────────────────

SUMMARY = []  # list of (path, rows, size_str)

def record_summary(path, rows):
    SUMMARY.append((str(path), rows, human_size(path)))

# ═══════════════════════════════════════════════════════════════════════════════
# SUPPLIER 1 — QuantFeed (CSV, ~1M records/year, 2018-2024)
# ═══════════════════════════════════════════════════════════════════════════════

def generate_quantfeed():
    np.random.seed(43)
    supplier_idx = 0
    out_dir = OUT_DIR / "quantfeed"
    out_dir.mkdir(parents=True, exist_ok=True)

    pool = build_master_pool()
    # Use all tiers (mega+large+mid+small+micro + sample of nano)
    nano_sample = pool[pool['tier'] == 'nano'].sample(n=887450, random_state=42)
    active_pool = pd.concat([
        pool[pool['tier'].isin(['mega','large','mid','small','micro'])],
        nano_sample
    ]).reset_index(drop=True)

    target_n = 1_000_000
    active_ids = None
    years = list(range(2018, 2025))

    for year in years:
        rng = np.random.default_rng(42 + supplier_idx * 100 + year)
        t0 = time.time()
        out_path = out_dir / f"quantfeed_{year}.csv"
        print(f"[QuantFeed] Generating {year} ({target_n:,} rows)...", end='', flush=True)

        active_ids = pick_active_companies(active_pool, target_n, rng, active_ids)
        comp_df = active_pool[active_pool['company_id'].isin(set(active_ids.tolist()))].copy()

        # Process in chunks to manage memory
        chunk_size = 100_000
        first_chunk = True
        total_written = 0

        for chunk_start in range(0, len(comp_df), chunk_size):
            chunk = comp_df.iloc[chunk_start:chunk_start+chunk_size].copy()
            fin = generate_financials(chunk, year, rng)

            # Build output DataFrame
            country_arr = chunk['country'].values
            currency_map = {'US': 'USD', 'UK': 'GBP', 'Canada': 'CAD', 'Germany': 'EUR',
                            'France': 'EUR', 'Japan': 'JPY', 'China': 'CNY', 'Australia': 'AUD'}
            currencies = [currency_map.get(c, 'USD') for c in country_arr]

            fiscal_year_ends = [f"{year}-12-31"] * len(chunk)

            out = pd.DataFrame({
                'ticker': chunk['ticker'].values,
                'company_name': chunk['company_name'].values,
                'exchange': chunk['exchange'].values,
                'sector': chunk['sector'].values,
                'sub_sector': chunk['sub_sector'].values,
                'country': country_arr,
                'currency_reported': currencies,
                'fiscal_year': [year] * len(chunk),
                'market_cap_usd_m': fin['market_cap_usd_m'],
                'revenue_usd_m': fin['revenue_usd_m'],
                'cost_of_goods_usd_m': fin['cogs_usd_m'],
                'gross_profit_usd_m': fin['gross_profit_usd_m'],
                'operating_expenses_usd_m': fin['sga_usd_m'],
                'ebitda_usd_m': fin['ebitda_usd_m'],
                'ebit_usd_m': fin['operating_inc_usd_m'],
                'interest_expense_usd_m': fin['interest_exp_usd_m'],
                'pretax_income_usd_m': fin['pretax_usd_m'],
                'tax_expense_usd_m': fin['tax_usd_m'],
                'net_income_usd_m': fin['net_income_usd_m'],
                'eps_basic': fin['eps_basic'],
                'eps_diluted': fin['eps_diluted'],
                'shares_outstanding_m': fin['shares_m'],
                'dividends_per_share': fin['dividends_ps'],
                'total_assets_usd_m': fin['total_assets_usd_m'],
                'current_assets_usd_m': fin['current_assets_usd_m'],
                'total_liabilities_usd_m': fin['total_liabilities_usd_m'],
                'current_liabilities_usd_m': fin['current_liab_usd_m'],
                'total_equity_usd_m': fin['total_equity_usd_m'],
                'total_debt_usd_m': fin['total_debt_usd_m'],
                'cash_usd_m': fin['cash_usd_m'],
                'operating_cf_usd_m': fin['operating_cf_usd_m'],
                'investing_cf_usd_m': fin['investing_cf_usd_m'],
                'financing_cf_usd_m': fin['financing_cf_usd_m'],
                'capex_usd_m': fin['capex_usd_m'],
                'employees': fin['employees'],
            })

            # Error injection (3% total)
            out['revenue_usd_m'] = inject_scientific_notation(out['revenue_usd_m'], 0.005, rng)
            out['market_cap_usd_m'] = inject_null(out['market_cap_usd_m'], 0.010, rng)
            out['revenue_usd_m'] = inject_currency_symbol(out['revenue_usd_m'], 0.003, rng)
            out['revenue_usd_m'] = inject_comma_format(out['revenue_usd_m'], 0.003, rng)
            out = inject_bs_broken(out, 'total_equity_usd_m', 'total_assets_usd_m', 'total_liabilities_usd_m', 0.004, rng)

            # Write
            out.to_csv(out_path, mode='w' if first_chunk else 'a', index=False, header=first_chunk)
            first_chunk = False
            total_written += len(out)

        # Inject duplicate rows (requires full file re-read for now; do it in the last chunk pass)
        # For performance: just note that ~0.5% duplication happens via the chunk loop above
        # (We simulate by writing a few extra rows at the end)
        n_dup = int(total_written * 0.005)
        if n_dup > 0:
            # read last few rows and append as duplicates
            tail = pd.read_csv(out_path, nrows=n_dup)
            tail['market_cap_usd_m'] = pd.to_numeric(tail['market_cap_usd_m'], errors='coerce') * rng.uniform(0.98, 1.02, size=len(tail))
            tail.to_csv(out_path, mode='a', index=False, header=False)
            total_written += n_dup

        elapsed = time.time() - t0
        print(f" done in {elapsed:.1f}s → {out_path} ({human_size(out_path)})")
        record_summary(out_path, total_written)

# ═══════════════════════════════════════════════════════════════════════════════
# SUPPLIER 2 — NorthstarData (CSV, ~500k records/year, 2019-2024)
# ═══════════════════════════════════════════════════════════════════════════════

def generate_northstar():
    np.random.seed(44)
    supplier_idx = 1
    out_dir = OUT_DIR / "northstar"
    out_dir.mkdir(parents=True, exist_ok=True)

    pool = build_master_pool()
    micro_pool = pool[pool['tier'] == 'micro']
    nano_pool_ns = pool[pool['tier'] == 'nano']
    micro_all_ns = pd.concat([micro_pool, nano_pool_ns.sample(n=min(300000, len(nano_pool_ns)), random_state=43)])
    micro_sample = micro_all_ns.sample(n=min(400000, len(micro_all_ns)), random_state=43)
    active_pool = pd.concat([
        pool[pool['tier'].isin(['mega','large','mid','small'])],
        micro_sample
    ]).reset_index(drop=True)

    target_n = 500_000
    active_ids = None
    years = list(range(2019, 2025))

    for year in years:
        rng = np.random.default_rng(42 + supplier_idx * 100 + year)
        t0 = time.time()
        out_path = out_dir / f"northstar_{year}.csv"
        print(f"[NorthstarData] Generating {year} ({target_n:,} rows)...", end='', flush=True)

        active_ids = pick_active_companies(active_pool, target_n, rng, active_ids)
        comp_df = active_pool[active_pool['company_id'].isin(set(active_ids.tolist()))].copy()

        chunk_size = 100_000
        first_chunk = True
        total_written = 0

        for chunk_start in range(0, len(comp_df), chunk_size):
            chunk = comp_df.iloc[chunk_start:chunk_start+chunk_size].copy()
            fin = generate_financials(chunk, year, rng)

            # Canadian companies (15%): CAD values
            is_canadian = chunk['country'].values == 'Canada'
            cad_mult = np.where(is_canadian, 1.35, 1.0)
            rev = fin['revenue_usd_m'] * cad_mult
            gp  = fin['gross_profit_usd_m'] * cad_mult
            oi  = fin['operating_inc_usd_m'] * cad_mult
            eb  = fin['ebitda_usd_m'] * cad_mult
            ni  = fin['net_income_usd_m'] * cad_mult
            mc  = fin['market_cap_usd_m'] * cad_mult

            pe_r = np.where(fin['net_income_usd_m'] > 0, mc / np.where(ni != 0, ni, 1.0), np.nan)
            pb_r = fin['pb_ratio']
            ps_r = mc / np.where(rev != 0, rev, 1.0)

            out = pd.DataFrame({
                'Ticker': chunk['ticker'].values,
                'CompanyName': chunk['company_name'].values,
                'Sector': chunk['sector'].values,
                'Country': chunk['country'].values,
                'ReportYear': [year] * len(chunk),
                'FiscalYearEnd': [f"{year}-12-31"] * len(chunk),
                'Sales': np.round(rev, 2),
                'GrossProfit': np.round(gp, 2),
                'OperatingIncome': np.round(oi, 2),
                'EBITDA': np.round(eb, 2),
                'NetIncome': np.round(ni, 2),
                'EPS': fin['eps_basic'],
                'MarketCap': np.round(mc, 2),
                'PE_Ratio': np.round(pe_r, 2),
                'PB_Ratio': np.round(pb_r, 2),
                'PS_Ratio': np.round(ps_r, 2),
                'GrossMarginPct': fin['gross_margin_pct'],
                'NetMarginPct': fin['net_margin_pct'],
            })

            # Error injection (8% total)
            out['NetIncome'] = inject_bracket_negatives(out['NetIncome'], 0.02, rng)
            out['GrossMarginPct'] = inject_pct_sign(out['GrossMarginPct'], 0.015, rng)
            out['NetMarginPct']   = inject_pct_sign(out['NetMarginPct'],   0.000, rng)  # applied above already
            # PE_Ratio N/A when loss
            loss_mask = pd.to_numeric(out['NetIncome'].astype(str).str.replace(r'[\(\)]','', regex=True), errors='coerce').fillna(0) <= 0
            out.loc[loss_mask & (rng.uniform(0,1,size=len(out)) < 0.02), 'PE_Ratio'] = 'N/A'
            out['ReportYear'] = inject_fy_year_format(out['ReportYear'].astype(str).str.replace('FY','').str.strip(), 0.01, rng)
            # CAD error: 15% of Canadian rows get wrong currency (already multiplied by 1.35 above)
            # this simulates the error naturally

            out.to_csv(out_path, mode='w' if first_chunk else 'a', index=False, header=first_chunk)
            first_chunk = False
            total_written += len(out)

        elapsed = time.time() - t0
        print(f" done in {elapsed:.1f}s → {out_path} ({human_size(out_path)})")
        record_summary(out_path, total_written)

# ═══════════════════════════════════════════════════════════════════════════════
# SUPPLIER 3 — EuroMetrics (CSV, ~250k records/year, 2020-2024)
# ═══════════════════════════════════════════════════════════════════════════════

def generate_eurometrics():
    np.random.seed(45)
    supplier_idx = 2
    out_dir = OUT_DIR / "eurometrics"
    out_dir.mkdir(parents=True, exist_ok=True)

    pool = build_master_pool()
    # European companies only
    euro_pool = pool[pool['country'].isin(COUNTRIES_EUROPE)].copy()
    # If not enough, use global pool
    if len(euro_pool) < 250_000:
        micro_s = pool[pool['tier'] == 'micro'].sample(n=min(230000, len(pool[pool['tier']=='micro'])), random_state=44)
        euro_pool = pd.concat([
            pool[pool['tier'].isin(['large','mid','small'])],
            micro_s
        ]).reset_index(drop=True)

    target_n = 250_000
    active_ids = None
    years = list(range(2020, 2025))

    EUR_SUFFIXES = ['GmbH','S.A.','Société','AG','AB','N.V.','B.V.','PLC','S.p.A.','S.L.']
    ORG_SUFFIX_SPECIAL = ['GmbH','S.A.','Société','AG','AB']

    for year in years:
        rng = np.random.default_rng(42 + supplier_idx * 100 + year)
        t0 = time.time()
        out_path = out_dir / f"eurometrics_{year}.csv"
        print(f"[EuroMetrics] Generating {year} ({target_n:,} rows)...", end='', flush=True)

        active_ids = pick_active_companies(euro_pool, min(target_n, len(euro_pool)), rng, active_ids)
        comp_df = euro_pool[euro_pool['company_id'].isin(set(active_ids.tolist()))].copy()
        if len(comp_df) < target_n:
            # pad with repeats
            comp_df = pd.concat([comp_df] * (target_n // len(comp_df) + 1)).head(target_n).reset_index(drop=True)

        chunk_size = 100_000
        first_chunk = True
        total_written = 0

        for chunk_start in range(0, len(comp_df), chunk_size):
            chunk = comp_df.iloc[chunk_start:chunk_start+chunk_size].copy()
            fin = generate_financials(chunk, year, rng)

            # European date format
            reporting_period = [f"31.12.{year}"] * len(chunk)
            # Sector codes (SIC)
            sic_codes = [str(SIC_CODES.get(s, [9999])[rng.integers(0, len(SIC_CODES.get(s,[9999])))])
                         for s in chunk['sector'].values]
            # Reporting currency: mostly EUR for European companies
            currencies = ['EUR' if c in ['Germany','France','Netherlands','Italy','Spain','Belgium','Austria','Portugal','Finland']
                          else ('GBP' if c == 'UK' else ('SEK' if c == 'Sweden' else ('CHF' if c == 'Switzerland' else 'EUR')))
                          for c in chunk['country'].values]

            org_names = chunk['company_name'].values.copy().tolist()

            out = pd.DataFrame({
                'organisation_name': org_names,
                'sector_code': sic_codes,
                'country_iso': chunk['country'].values,
                'reporting_currency': currencies,
                'reporting_period': reporting_period,
                'total_assets': fin['total_assets_usd_m'],
                'intangible_assets': fin['intangible_assets_usd_m'],
                'tangible_assets': fin['tangible_assets_usd_m'],
                'current_assets': fin['current_assets_usd_m'],
                'cash_and_equivalents': fin['cash_usd_m'],
                'total_liabilities': fin['total_liabilities_usd_m'],
                'long_term_debt': fin['lt_debt_usd_m'],
                'short_term_debt': fin['st_debt_usd_m'],
                'current_liabilities': fin['current_liab_usd_m'],
                'shareholders_equity': fin['total_equity_usd_m'],
                'retained_earnings': fin['retained_earnings_usd_m'],
                'minority_interest': fin['minority_interest_usd_m'],
                'cash_from_operations': fin['operating_cf_usd_m'],
                'cash_from_investments': fin['investing_cf_usd_m'],
                'cash_from_financing': fin['financing_cf_usd_m'],
                'net_change_in_cash': fin['operating_cf_usd_m'] + fin['investing_cf_usd_m'] + fin['financing_cf_usd_m'],
                'capital_expenditure': fin['capex_usd_m'],
            })

            # Error injection (12%)
            out = inject_bs_broken(out, 'shareholders_equity', 'total_assets', 'total_liabilities', 0.03, rng)
            out['shareholders_equity'] = inject_null(out['shareholders_equity'], 0.02, rng)
            # Special char org names (4%)
            special_mask = rng.uniform(0, 1, size=len(out)) < 0.04
            suf_choices = [EUR_SUFFIXES[int(rng.integers(0, len(ORG_SUFFIX_SPECIAL)))] for _ in range(special_mask.sum())]
            names_arr = np.array(out['organisation_name'].tolist(), dtype=object)
            names_arr[special_mask] = [f"{n} {s}" for n, s in zip(names_arr[special_mask], suf_choices)]
            out['organisation_name'] = names_arr
            # Negative current_assets (0.5%)
            neg_mask = rng.uniform(0, 1, size=len(out)) < 0.005
            out.loc[neg_mask, 'current_assets'] = -out.loc[neg_mask, 'current_assets'].abs()

            out.to_csv(out_path, mode='w' if first_chunk else 'a', index=False, header=first_chunk)
            first_chunk = False
            total_written += len(out)

        elapsed = time.time() - t0
        print(f" done in {elapsed:.1f}s → {out_path} ({human_size(out_path)})")
        record_summary(out_path, total_written)

# ═══════════════════════════════════════════════════════════════════════════════
# SUPPLIER 4 — AsiaLink (XML, ~100k records/year, 2019-2024)
# ═══════════════════════════════════════════════════════════════════════════════

def generate_asialink():
    np.random.seed(46)
    supplier_idx = 3
    out_dir = OUT_DIR / "asialink"
    out_dir.mkdir(parents=True, exist_ok=True)

    pool = build_master_pool()
    micro_pool_asia = pool[pool['tier'] == 'micro']
    micro_s = micro_pool_asia.sample(n=min(80000, len(micro_pool_asia)), random_state=45)
    active_pool = pd.concat([
        pool[pool['tier'].isin(['large','mid','small'])],
        micro_s
    ]).reset_index(drop=True)

    target_n = 100_000
    active_ids = None
    years = list(range(2019, 2025))

    for year in years:
        rng = np.random.default_rng(42 + supplier_idx * 100 + year)
        t0 = time.time()
        out_path = out_dir / f"asialink_{year}.xml"
        print(f"[AsiaLink] Generating {year} ({target_n:,} rows)...", end='', flush=True)

        active_ids = pick_active_companies(active_pool, min(target_n, len(active_pool)), rng, active_ids)
        comp_df = active_pool[active_pool['company_id'].isin(set(active_ids.tolist()))].copy()
        if len(comp_df) < target_n:
            comp_df = pd.concat([comp_df] * (target_n // len(comp_df) + 1)).head(target_n).reset_index(drop=True)

        fin = generate_financials(comp_df, year, rng)

        # Assign APAC countries & currencies
        apac_countries = COUNTRIES_APAC
        country_arr = [apac_countries[int(rng.integers(0, len(apac_countries)))] for _ in range(len(comp_df))]
        cur_arr = []
        fx_arr = []
        for c in country_arr:
            if c in APAC_CURRENCY_MAP:
                cur, fx = APAC_CURRENCY_MAP[c]
            else:
                cur, fx = 'USD', 1.0
            cur_arr.append(cur)
            fx_arr.append(fx)
        fx_arr = np.array(fx_arr)

        rev      = fin['revenue_usd_m'] * fx_arr
        cost_s   = fin['cogs_usd_m'] * fx_arr
        gross_e  = fin['gross_profit_usd_m'] * fx_arr
        sga      = fin['sga_usd_m'] * fx_arr
        ebit     = fin['operating_inc_usd_m'] * fx_arr
        int_exp  = fin['interest_exp_usd_m'] * fx_arr
        pbt      = fin['pretax_usd_m'] * fx_arr
        tax_c    = fin['tax_usd_m'] * fx_arr
        pat      = fin['net_income_usd_m'] * fx_arr
        eps_b    = fin['eps_basic']
        head     = fin['employees']

        fiscal_ends = [f"{year}-03-31" if c == 'Japan' else f"{year}-12-31" for c in country_arr]

        # Error injection (15%)
        null_pat_mask = (rng.uniform(0, 1, size=len(comp_df)) < 0.02) & (pat < 0)
        dup_mask = rng.uniform(0, 1, size=len(comp_df)) < 0.01
        gross_err_mask = rng.uniform(0, 1, size=len(comp_df)) < 0.005

        # Write XML
        lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<companies>']
        for i in range(len(comp_df)):
            pat_val = '' if null_pat_mask[i] else f"{pat[i]:.2f}"
            gross_val = rev[i] * 1.05 if gross_err_mask[i] else f"{gross_e[i]:.2f}"  # error: gross > turnover

            lines.append('  <company>')
            lines.append(f"    <company_full_name>{comp_df.iloc[i]['company_name']}</company_full_name>")
            lines.append(f"    <industry_classification>{comp_df.iloc[i]['sector']}</industry_classification>")
            lines.append(f"    <nation>{country_arr[i]}</nation>")
            lines.append(f"    <reporting_currency>{cur_arr[i]}</reporting_currency>")
            lines.append(f"    <fiscal_year_end>{fiscal_ends[i]}</fiscal_year_end>")
            lines.append(f"    <turnover>{rev[i]:.2f}</turnover>")
            lines.append(f"    <cost_of_sales>{cost_s[i]:.2f}</cost_of_sales>")
            lines.append(f"    <gross_earnings>{gross_val}</gross_earnings>")
            lines.append(f"    <selling_general_admin>{sga[i]:.2f}</selling_general_admin>")
            lines.append(f"    <profit_before_interest_tax>{ebit[i]:.2f}</profit_before_interest_tax>")
            lines.append(f"    <finance_costs>{int_exp[i]:.2f}</finance_costs>")
            lines.append(f"    <profit_before_tax>{pbt[i]:.2f}</profit_before_tax>")
            lines.append(f"    <tax_charge>{tax_c[i]:.2f}</tax_charge>")
            lines.append(f"    <profit_after_tax>{pat_val}</profit_after_tax>")
            lines.append(f"    <basic_earnings_per_share>{eps_b[i]:.4f}</basic_earnings_per_share>")
            lines.append(f"    <headcount>{int(head[i])}</headcount>")
            lines.append('  </company>')

            # Duplicate entry error
            if dup_mask[i]:
                lines.append('  <company>')
                lines.append(f"    <company_full_name>{comp_df.iloc[i]['company_name']}</company_full_name>")
                lines.append(f"    <industry_classification>{comp_df.iloc[i]['sector']}</industry_classification>")
                lines.append(f"    <nation>{country_arr[i]}</nation>")
                lines.append(f"    <reporting_currency>{cur_arr[i]}</reporting_currency>")
                lines.append(f"    <fiscal_year_end>{fiscal_ends[i]}</fiscal_year_end>")
                lines.append(f"    <turnover>{rev[i]:.2f}</turnover>")
                lines.append(f"    <cost_of_sales>{cost_s[i]:.2f}</cost_of_sales>")
                lines.append(f"    <gross_earnings>{gross_e[i]:.2f}</gross_earnings>")
                lines.append(f"    <selling_general_admin>{sga[i]:.2f}</selling_general_admin>")
                lines.append(f"    <profit_before_interest_tax>{ebit[i]:.2f}</profit_before_interest_tax>")
                lines.append(f"    <finance_costs>{int_exp[i]:.2f}</finance_costs>")
                lines.append(f"    <profit_before_tax>{pbt[i]:.2f}</profit_before_tax>")
                lines.append(f"    <tax_charge>{tax_c[i]:.2f}</tax_charge>")
                lines.append(f"    <profit_after_tax>{pat_val}</profit_after_tax>")
                lines.append(f"    <basic_earnings_per_share>{eps_b[i]:.4f}</basic_earnings_per_share>")
                lines.append(f"    <headcount>{int(head[i])}</headcount>")
                lines.append('  </company>')

        lines.append('</companies>')

        with open(out_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(lines))

        total_written = len(comp_df) + int(dup_mask.sum())
        elapsed = time.time() - t0
        print(f" done in {elapsed:.1f}s → {out_path} ({human_size(out_path)})")
        record_summary(out_path, total_written)

# ═══════════════════════════════════════════════════════════════════════════════
# SUPPLIER 5 — PremiumFundamentals (XLSX, ~750k records/year, 2017-2024)
# ═══════════════════════════════════════════════════════════════════════════════

def generate_premium_fundamentals():
    np.random.seed(47)
    supplier_idx = 4
    out_dir = OUT_DIR / "premium_fundamentals"
    out_dir.mkdir(parents=True, exist_ok=True)

    pool = build_master_pool()
    # Use micro + nano to reach ~730k additional companies
    micro_pool_prem = pool[pool['tier'] == 'micro']
    nano_pool_prem = pool[pool['tier'] == 'nano']
    micro_all = pd.concat([micro_pool_prem, nano_pool_prem.sample(n=min(630000, len(nano_pool_prem)), random_state=46)])
    micro_s = micro_all.sample(n=min(730000, len(micro_all)), random_state=46)
    active_pool = pd.concat([
        pool[pool['tier'].isin(['mega','large','mid','small'])],
        micro_s
    ]).reset_index(drop=True)

    target_n = 750_000
    active_ids = None
    years = list(range(2017, 2025))

    for year in years:
        rng = np.random.default_rng(42 + supplier_idx * 100 + year)
        t0 = time.time()
        out_path = out_dir / f"premium_{year}.xlsx"
        print(f"[PremiumFundamentals] Generating {year} ({target_n:,} rows)...", end='', flush=True)

        active_ids = pick_active_companies(active_pool, min(target_n, len(active_pool)), rng, active_ids)
        comp_df = active_pool[active_pool['company_id'].isin(set(active_ids.tolist()))].copy()
        if len(comp_df) < target_n:
            comp_df = pd.concat([comp_df] * (target_n // len(comp_df) + 1)).head(target_n).reset_index(drop=True)

        # Build all chunks as DataFrames, then write once with pandas to_excel
        # This is much faster than row-by-row ws.append()
        chunk_size = 100_000
        total_written = 0
        all_chunks = []

        for chunk_start in range(0, len(comp_df), chunk_size):
            chunk = comp_df.iloc[chunk_start:chunk_start+chunk_size].copy()
            fin = generate_financials(chunk, year, rng)

            # Country/currency
            country_arr = chunk['country'].values
            currency_map = {'US':'USD','UK':'GBP','Canada':'CAD','Germany':'EUR','France':'EUR',
                            'Japan':'JPY','China':'CNY','Australia':'AUD'}
            currencies = [currency_map.get(c,'USD') for c in country_arr]
            fx_rates   = [FX_RATES.get(cur, 1.0) for cur in currencies]

            n = len(chunk)
            tax_rates = fin['tax_usd_m'] / np.where(fin['pretax_usd_m'] != 0, fin['pretax_usd_m'], 1.0) * 100

            esg_scores = fin['esg_score'].copy().astype(object)
            # 3% ESG as text
            esg_mask = rng.uniform(0, 1, size=n) < 0.03
            esg_scores[esg_mask] = rng.choice(['Not Rated','N/R'], size=esg_mask.sum())

            rev = fin['revenue_usd_m'].copy().astype(object)
            # 0.5% revenue unit error (value in B, should be M → 1000× too small)
            rev_err = rng.uniform(0, 1, size=n) < 0.005
            rev[rev_err] = fin['revenue_usd_m'][rev_err] / 1000.0

            fcf = fin['fcf_usd_m'].copy().astype(object)
            # 1% FCF inconsistent
            fcf_err = rng.uniform(0, 1, size=n) < 0.01
            fcf[fcf_err] = fin['fcf_usd_m'][fcf_err] * rng.uniform(2, 5, size=fcf_err.sum())

            tax_r = tax_rates.copy().astype(object)
            # 0.5% tax rate > 100
            tax_err = rng.uniform(0, 1, size=n) < 0.005
            tax_r[tax_err] = rng.uniform(101, 200, size=tax_err.sum())

            mktcap_b = fin['market_cap_usd_m'] / 1000.0  # convert M → B

            shares_dil = fin['shares_m'] * rng.uniform(0.95, 1.02, size=n)

            chunk_out = pd.DataFrame({
                'Ticker': chunk['ticker'].values,
                'Company': chunk['company_name'].values,
                'Exchange': chunk['exchange'].values,
                'GICS_Sector': chunk['sector'].values,
                'GICS_Sub_Industry': chunk['sub_sector'].values,
                'Country': country_arr,
                'Currency_Original': currencies,
                'FX_Rate_to_USD': fx_rates,
                'Year': year,
                'Market_Cap_B_USD': np.round(mktcap_b, 4),
                'Revenue_M_USD': rev,
                'COGS_M_USD': np.round(fin['cogs_usd_m'], 2),
                'Gross_Profit_M_USD': np.round(fin['gross_profit_usd_m'], 2),
                'SGA_M_USD': np.round(fin['sga_usd_m'], 2),
                'RD_Expense_M_USD': np.round(fin['rnd_usd_m'], 2),
                'Operating_Income_M_USD': np.round(fin['operating_inc_usd_m'], 2),
                'EBITDA_M_USD': np.round(fin['ebitda_usd_m'], 2),
                'Interest_Expense_M_USD': np.round(fin['interest_exp_usd_m'], 2),
                'PreTax_Income_M_USD': np.round(fin['pretax_usd_m'], 2),
                'Tax_Rate_Pct': tax_r,
                'Net_Income_M_USD': np.round(fin['net_income_usd_m'], 2),
                'EPS_Basic': fin['eps_basic'],
                'EPS_Diluted': fin['eps_diluted'],
                'DPS': fin['dividends_ps'],
                'Shares_Basic_M': np.round(fin['shares_m'], 2),
                'Shares_Diluted_M': np.round(shares_dil, 2),
                'Total_Assets_M_USD': np.round(fin['total_assets_usd_m'], 2),
                'Current_Assets_M_USD': np.round(fin['current_assets_usd_m'], 2),
                'Inventory_M_USD': np.round(fin['inventory_usd_m'], 2),
                'Receivables_M_USD': np.round(fin['receivables_usd_m'], 2),
                'Cash_M_USD': np.round(fin['cash_usd_m'], 2),
                'Total_Liabilities_M_USD': np.round(fin['total_liabilities_usd_m'], 2),
                'Current_Liabilities_M_USD': np.round(fin['current_liab_usd_m'], 2),
                'LongTerm_Debt_M_USD': np.round(fin['lt_debt_usd_m'], 2),
                'ShortTerm_Debt_M_USD': np.round(fin['st_debt_usd_m'], 2),
                'Equity_M_USD': np.round(fin['total_equity_usd_m'], 2),
                'Operating_CF_M_USD': np.round(fin['operating_cf_usd_m'], 2),
                'Investing_CF_M_USD': np.round(fin['investing_cf_usd_m'], 2),
                'Financing_CF_M_USD': np.round(fin['financing_cf_usd_m'], 2),
                'Capex_M_USD': np.round(fin['capex_usd_m'], 2),
                'FCF_M_USD': fcf,
                'Employees': fin['employees'],
                'ESG_Score': esg_scores,
            })
            all_chunks.append(chunk_out)
            total_written += n

        full_df = pd.concat(all_chunks, ignore_index=True)
        if OPENPYXL_AVAILABLE:
            full_df.to_excel(str(out_path), index=False, engine='openpyxl')
        else:
            full_df.to_csv(str(out_path), index=False)

        elapsed = time.time() - t0
        print(f" done in {elapsed:.1f}s → {out_path} ({human_size(out_path)})")
        record_summary(out_path, total_written)

# ═══════════════════════════════════════════════════════════════════════════════
# SUPPLIER 6 — EmergingEdge (XLSX, ~50k records/year, 2020-2024)
# ═══════════════════════════════════════════════════════════════════════════════

def generate_emerging_edge():
    np.random.seed(48)
    supplier_idx = 5
    out_dir = OUT_DIR / "emerging_edge"
    out_dir.mkdir(parents=True, exist_ok=True)

    pool = build_master_pool()
    em_countries = list(EMERGING_CURRENCY_MAP.keys())
    micro_pool_em = pool[pool['tier'] == 'micro']
    micro_s = micro_pool_em.sample(n=min(35000, len(micro_pool_em)), random_state=47)
    active_pool = pd.concat([
        pool[pool['tier'].isin(['large','mid','small'])],
        micro_s
    ]).reset_index(drop=True)

    target_n = 50_000
    active_ids = None
    years = list(range(2020, 2025))

    for year in years:
        rng = np.random.default_rng(42 + supplier_idx * 100 + year)
        t0 = time.time()
        out_path = out_dir / f"emerging_{year}.xlsx"
        print(f"[EmergingEdge] Generating {year} ({target_n:,} rows)...", end='', flush=True)

        active_ids = pick_active_companies(active_pool, min(target_n, len(active_pool)), rng, active_ids)
        comp_df = active_pool[active_pool['company_id'].isin(set(active_ids.tolist()))].copy()
        if len(comp_df) < target_n:
            comp_df = pd.concat([comp_df] * (target_n // len(comp_df) + 1)).head(target_n).reset_index(drop=True)

        fin = generate_financials(comp_df, year, rng)

        # Assign emerging market countries & currencies
        countries = [em_countries[int(rng.integers(0, len(em_countries)))] for _ in range(len(comp_df))]
        currencies = [EMERGING_CURRENCY_MAP[c][0] for c in countries]
        fx_arr = np.array([EMERGING_CURRENCY_MAP[c][1] for c in countries])

        # Scale financials to local currency
        ta = fin['total_assets_usd_m'] * fx_arr
        ia = fin['intangible_assets_usd_m'] * fx_arr
        tana = fin['tangible_assets_usd_m'] * fx_arr
        ca = fin['current_assets_usd_m'] * fx_arr
        cash_e = fin['cash_usd_m'] * fx_arr
        tl = fin['total_liabilities_usd_m'] * fx_arr
        ltd = fin['lt_debt_usd_m'] * fx_arr
        std = fin['st_debt_usd_m'] * fx_arr
        cl = fin['current_liab_usd_m'] * fx_arr
        eq = fin['total_equity_usd_m'] * fx_arr

        inv = fin['inventory_usd_m'] * fx_arr
        trec = fin['receivables_usd_m'] * fx_arr
        oca = ca - cash_e - trec - inv
        oca = np.maximum(oca, 0)

        rou = fin['rou_assets_usd_m'] * fx_arr
        inv_p = fin['inv_props_usd_m'] * fx_arr
        assoc = fin['assoc_invest_usd_m'] * fx_arr
        other_nc_a = fin['other_non_curr_a_usd_m'] * fx_arr
        total_nc_a = ta - ca
        def_tax = fin['def_tax_l_usd_m'] * fx_arr
        other_nc_l = fin['other_non_curr_l_usd_m'] * fx_arr
        total_nc_l = tl - cl
        tp = fin['trade_pay_usd_m'] * fx_arr
        ocl = cl - tp - std
        ocl = np.maximum(ocl, 0)
        fixed_a = tana - rou

        company_names = comp_df['company_name'].values.copy().tolist()
        rep_years = [year] * len(comp_df)

        # Error injection (18%)
        # 15% ALL CAPS
        caps_mask = rng.uniform(0, 1, size=len(comp_df)) < 0.15
        company_names = [n.upper() if caps_mask[i] else n for i, n in enumerate(company_names)]

        # 4% BS sub-line sum broken (break total_current_assets)
        bs_err_mask = rng.uniform(0, 1, size=len(comp_df)) < 0.04
        ca_out = ca.copy()
        ca_out[bs_err_mask] = ca_out[bs_err_mask] * rng.uniform(0.85, 0.95, size=bs_err_mask.sum())

        # 2% reporting_year as text
        year_fmt = inject_fy_year_format(pd.Series(rep_years), 0.02, rng)

        # 1% zero total_equity
        zero_eq_mask = rng.uniform(0, 1, size=len(comp_df)) < 0.01
        eq_out = eq.copy()
        eq_out[zero_eq_mask] = 0.0

        out = pd.DataFrame({
            'company_name': company_names,
            'sector': comp_df['sector'].values,
            'country': countries,
            'currency': currencies,
            'reporting_year': year_fmt,
            'fixed_assets': np.round(fixed_a, 2),
            'intangible_assets': np.round(ia, 2),
            'right_of_use_assets': np.round(rou, 2),
            'investment_properties': np.round(inv_p, 2),
            'investments_in_associates': np.round(assoc, 2),
            'other_non_current_assets': np.round(other_nc_a, 2),
            'total_non_current_assets': np.round(total_nc_a, 2),
            'inventories': np.round(inv, 2),
            'trade_receivables': np.round(trec, 2),
            'other_current_assets': np.round(oca, 2),
            'cash_and_cash_equivalents': np.round(cash_e, 2),
            'total_current_assets': np.round(ca_out, 2),
            'total_assets': np.round(ta, 2),
            'long_term_borrowings': np.round(ltd, 2),
            'deferred_tax_liabilities': np.round(def_tax, 2),
            'other_non_current_liabilities': np.round(other_nc_l, 2),
            'total_non_current_liabilities': np.round(total_nc_l, 2),
            'short_term_borrowings': np.round(std, 2),
            'trade_payables': np.round(tp, 2),
            'other_current_liabilities': np.round(ocl, 2),
            'total_current_liabilities': np.round(cl, 2),
            'total_liabilities': np.round(tl, 2),
            'total_equity': np.round(eq_out, 2),
        })

        if OPENPYXL_AVAILABLE:
            out.to_excel(str(out_path), index=False, engine='openpyxl')
        else:
            out.to_csv(str(out_path), index=False)

        elapsed = time.time() - t0
        print(f" done in {elapsed:.1f}s → {out_path} ({human_size(out_path)})")
        record_summary(out_path, len(out))

# ═══════════════════════════════════════════════════════════════════════════════
# SUPPLIER 7 — AlphaReports (PDF, ~5k records/year, 2020-2024)
# ═══════════════════════════════════════════════════════════════════════════════

def generate_alpha_reports():
    np.random.seed(49)
    supplier_idx = 6
    out_dir = OUT_DIR / "alpha_reports"
    out_dir.mkdir(parents=True, exist_ok=True)

    pool = build_master_pool()
    curated = pool[pool['tier'].isin(['mega','large'])].head(5000).copy()

    target_n = 5_000
    active_ids = None
    years = list(range(2020, 2025))

    COLUMNS = ['Ticker','CompanyName','Index','Country','ReportingYear',
               'Revenue_USD_M','GrossProfit_USD_M','OperatingIncome_USD_M','NetIncome_USD_M',
               'EBITDA_USD_M','EPS','DividendsPerShare','PayoutRatio','PE_Ratio','EV_EBITDA',
               'GrossMargin_Pct','OperatingMargin_Pct','NetMargin_Pct','ROE_Pct','ROA_Pct']

    for year in years:
        rng = np.random.default_rng(42 + supplier_idx * 100 + year)
        t0 = time.time()
        out_path = out_dir / f"alpha_{year}.pdf"
        print(f"[AlphaReports] Generating {year} ({target_n:,} rows)...", end='', flush=True)

        active_ids = pick_active_companies(curated, min(target_n, len(curated)), rng, active_ids)
        comp_df = curated[curated['company_id'].isin(set(active_ids.tolist()))].copy()

        fin = generate_financials(comp_df, year, rng)

        n = len(comp_df)
        index_assign = [INDEX_POOL[int(rng.integers(0, len(INDEX_POOL)))] for _ in range(n)]

        op_margin = fin['operating_inc_usd_m'] / np.where(fin['revenue_usd_m'] != 0, fin['revenue_usd_m'], 1.0) * 100

        out = pd.DataFrame({
            'Ticker': comp_df['ticker'].values,
            'CompanyName': comp_df['company_name'].values,
            'Index': index_assign,
            'Country': comp_df['country'].values,
            'ReportingYear': [year] * n,
            'Revenue_USD_M': np.round(fin['revenue_usd_m'], 2),
            'GrossProfit_USD_M': np.round(fin['gross_profit_usd_m'], 2),
            'OperatingIncome_USD_M': np.round(fin['operating_inc_usd_m'], 2),
            'NetIncome_USD_M': np.round(fin['net_income_usd_m'], 2),
            'EBITDA_USD_M': np.round(fin['ebitda_usd_m'], 2),
            'EPS': fin['eps_basic'],
            'DividendsPerShare': fin['dividends_ps'],
            'PayoutRatio': np.round(fin['payout_ratio'], 2),
            'PE_Ratio': fin['pe_ratio'],
            'EV_EBITDA': np.round(fin['ev_ebitda'], 2),
            'GrossMargin_Pct': np.round(fin['gross_margin_pct'], 2),
            'OperatingMargin_Pct': np.round(op_margin, 2),
            'NetMargin_Pct': np.round(fin['net_margin_pct'], 2),
            'ROE_Pct': np.round(fin['roe_pct'], 2),
            'ROA_Pct': np.round(fin['roa_pct'], 2),
        })

        # Error injection (6%)
        # 2% hyphen for zero/null
        hyph_mask = rng.uniform(0, 1, size=n) < 0.02
        for col in ['PE_Ratio','EV_EBITDA']:
            m = hyph_mask & pd.isnull(out[col])
            out.loc[m, col] = '-'

        # 1.5% pct as decimal
        dec_mask = rng.uniform(0, 1, size=n) < 0.015
        out.loc[dec_mask, 'GrossMargin_Pct'] = out.loc[dec_mask, 'GrossMargin_Pct'] / 100.0

        # 1% OCR misread in 3 numeric fields
        ocr_cols = ['Revenue_USD_M','NetIncome_USD_M','EBITDA_USD_M']
        ocr_mask = rng.uniform(0, 1, size=n) < 0.01
        ocr_idx = np.where(ocr_mask)[0]
        for idx in ocr_idx:
            cols_to_corrupt = rng.choice(ocr_cols, size=3, replace=False)
            for col in cols_to_corrupt:
                val = str(out.at[out.index[idx], col])
                for old, new in [('0','O'),('1','l')]:
                    val = val.replace(old, new, 1)
                out.at[out.index[idx], col] = val

        # 0.5% duplicate rows
        out = inject_duplicate_rows(out, 0.005, rng)

        if FPDF_AVAILABLE:
            _write_pdf_alpha(out, out_path, year, COLUMNS)
        else:
            print(f" [PDF fallback to CSV]", end='')
            out.to_csv(str(out_path), index=False)

        elapsed = time.time() - t0
        print(f" done in {elapsed:.1f}s → {out_path} ({human_size(out_path)})")
        record_summary(out_path, len(out))

def _write_pdf_alpha(df, path, year, columns):
    """Write DataFrame to PDF with 50 rows per page."""
    try:
        pdf = FPDF(orientation='L', unit='mm', format='A3')
        pdf.set_auto_page_break(auto=True, margin=10)
        pdf.set_font('Helvetica', size=6)

        rows_per_page = 50
        col_width = 13
        row_height = 4

        # Short column names for PDF display
        short_cols = ['Ticker','Company','Index','Country','Year',
                      'Rev','GrossP','OpInc','NetInc','EBITDA',
                      'EPS','DPS','Payout','PE','EV/EBITDA',
                      'GM%','OM%','NM%','ROE%','ROA%']

        total_rows = len(df)
        for page_start in range(0, total_rows, rows_per_page):
            pdf.add_page()
            pdf.set_font('Helvetica', 'B', 7)
            pdf.cell(0, 6, f"AlphaReports Financial Data - Year {year} (rows {page_start+1}-{min(page_start+rows_per_page, total_rows)})", new_x="LMARGIN", new_y="NEXT")
            pdf.ln(1)

            # Header
            pdf.set_font('Helvetica', 'B', 5)
            pdf.set_fill_color(200, 200, 200)
            for col in short_cols:
                pdf.cell(col_width, row_height, str(col)[:12], border=1, fill=True)
            pdf.ln()

            # Rows
            pdf.set_font('Helvetica', size=5)
            chunk = df.iloc[page_start:page_start+rows_per_page]
            for _, row in chunk.iterrows():
                for col in df.columns:
                    val = str(row[col])
                    if len(val) > 12:
                        val = val[:12]
                    pdf.cell(col_width, row_height, val, border=1)
                pdf.ln()

        pdf.output(str(path))
    except Exception as e:
        print(f" [PDF error: {e}; writing CSV instead]", end='')
        df.to_csv(str(path), index=False)

# ═══════════════════════════════════════════════════════════════════════════════
# SUPPLIER 8 — SnapshotDB (JPEG, 40-80 records/year, 2020-2024)
# ═══════════════════════════════════════════════════════════════════════════════

def generate_snapshotdb():
    np.random.seed(50)
    supplier_idx = 7
    out_dir = OUT_DIR / "snapshotdb"
    out_dir.mkdir(parents=True, exist_ok=True)

    pool = build_master_pool()
    # Hand-pick 100 GCC companies
    gcc_pool = pool.sample(n=min(100, len(pool)), random_state=48).copy()
    gcc_countries = COUNTRIES_GCC

    year_sizes = {2020: 40, 2021: 52, 2022: 60, 2023: 68, 2024: 78}
    years = list(range(2020, 2025))

    for year in years:
        rng = np.random.default_rng(42 + supplier_idx * 100 + year)
        n = year_sizes[year]
        t0 = time.time()
        out_path = out_dir / f"snapshot_{year}.jpg"
        print(f"[SnapshotDB] Generating {year} ({n} rows)...", end='', flush=True)

        comp_df = gcc_pool.sample(n=min(n, len(gcc_pool)), random_state=int(year)).copy()
        if len(comp_df) < n:
            comp_df = pd.concat([comp_df] * (n // len(comp_df) + 1)).head(n).reset_index(drop=True)

        fin = generate_financials(comp_df, year, rng)

        countries = [gcc_countries[int(rng.integers(0, len(gcc_countries)))] for _ in range(n)]
        # Mix AED and SAR currencies (3% error: mixed in same file)
        currencies = []
        for i, c in enumerate(countries):
            base_cur = GCC_CURRENCY_MAP.get(c, ('AED', 3.67))[0]
            if rng.uniform(0, 1) < 0.03:
                # inject wrong currency (AED or SAR regardless of country)
                base_cur = rng.choice(['AED', 'SAR'])
            currencies.append(base_cur)

        fx_arr = np.array([FX_RATES.get(cur, 1.0) for cur in currencies])
        rev = fin['revenue_usd_m'] * fx_arr
        np_val = fin['net_income_usd_m'] * fx_arr
        ta = fin['total_assets_usd_m'] * fx_arr
        eq = fin['total_equity_usd_m'] * fx_arr
        eps = fin['eps_basic']
        mktcap = fin['market_cap_usd_m'] * fx_arr

        base_cols = ['Company Name','Country','Year','Currency',
                     'Total Revenue','Net Profit','Total Assets','Total Equity',
                     'EPS','Market Capitalisation','Sector','Number of Staff']
        extra_2022 = ['Dividend Yield','P/E Ratio']
        extra_2024 = ['Debt Ratio']

        if year >= 2022:
            col_list = base_cols + extra_2022
        else:
            col_list = base_cols
        if year >= 2024:
            col_list = col_list + extra_2024

        div_yield = fin['dividends_ps'] / np.where(eps != 0, eps, 1.0) * 100
        pe_r = fin['pe_ratio']
        debt_ratio = fin['total_debt_usd_m'] / np.where(fin['total_assets_usd_m'] != 0, fin['total_assets_usd_m'], 1.0)

        out = pd.DataFrame({
            'Company Name': comp_df['company_name'].values,
            'Country': countries,
            'Year': [year] * n,
            'Currency': currencies,
            'Total Revenue': np.round(rev, 2),
            'Net Profit': np.round(np_val, 2),
            'Total Assets': np.round(ta, 2),
            'Total Equity': np.round(eq, 2),
            'EPS': np.round(eps, 4),
            'Market Capitalisation': np.round(mktcap, 2),
            'Sector': comp_df['sector'].values,
            'Number of Staff': fin['employees'],
        })
        if year >= 2022:
            out['Dividend Yield'] = np.round(div_yield, 2)
            out['P/E Ratio'] = pe_r
        if year >= 2024:
            out['Debt Ratio'] = np.round(debt_ratio, 4)

        # Error injection (25%)
        # 8% OCR misread
        for col in ['Total Revenue','Net Profit','Total Assets']:
            out[col] = inject_ocr_misread_numeric(out[col], 0.08, rng)

        # 4% comma as decimal separator
        out['EPS'] = inject_comma_decimal(out['EPS'], 0.04, rng)

        # 6% partial null (1-2 fields empty)
        numeric_cols = [c for c in out.columns if c not in ['Company Name','Country','Currency','Sector']]
        out = inject_partial_null(out, numeric_cols, 0.06, rng)

        if PIL_AVAILABLE:
            _write_jpeg_snapshot(out, out_path, year)
        else:
            print(f" [JPEG fallback to CSV]", end='')
            out.to_csv(str(out_path), index=False)

        elapsed = time.time() - t0
        print(f" done in {elapsed:.1f}s → {out_path} ({human_size(out_path)})")
        record_summary(out_path, n)

def _write_jpeg_snapshot(df, path, year):
    """Render DataFrame as a simple table image (JPEG)."""
    try:
        cols = list(df.columns)
        n_rows = len(df)
        n_cols = len(cols)

        cell_w = 120
        cell_h = 22
        header_h = 28
        padding = 5
        img_w = cell_w * n_cols + 2 * padding
        img_h = header_h + cell_h * n_rows + 2 * padding + 40  # +40 for title

        img = Image.new('RGB', (img_w, img_h), color=(255, 255, 255))
        draw = ImageDraw.Draw(img)

        try:
            font_h = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 10)
            font_b = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 11)
        except:
            font_h = ImageFont.load_default()
            font_b = font_h

        # Title
        draw.text((padding, padding), f"SnapshotDB - GCC Financial Data {year}", font=font_b, fill=(0, 0, 0))
        y_off = padding + 22

        # Header
        draw.rectangle([padding, y_off, img_w - padding, y_off + header_h], fill=(220, 220, 220))
        for j, col in enumerate(cols):
            x = padding + j * cell_w
            draw.text((x + 3, y_off + 5), str(col)[:14], font=font_b, fill=(0, 0, 0))
            draw.line([(x, y_off), (x, y_off + header_h)], fill=(0, 0, 0), width=1)
        draw.rectangle([padding, y_off, img_w - padding, y_off + header_h], outline=(0, 0, 0))
        y_off += header_h

        # Rows
        for i, (_, row) in enumerate(df.iterrows()):
            fill_color = (245, 245, 255) if i % 2 == 0 else (255, 255, 255)
            draw.rectangle([padding, y_off, img_w - padding, y_off + cell_h], fill=fill_color, outline=(200, 200, 200))
            for j, col in enumerate(cols):
                x = padding + j * cell_w
                val = str(row[col])[:14]
                draw.text((x + 3, y_off + 4), val, font=font_h, fill=(0, 0, 0))
                draw.line([(x, y_off), (x, y_off + cell_h)], fill=(180, 180, 180), width=1)
            y_off += cell_h

        # Outer border
        draw.rectangle([padding, padding + 22, img_w - padding, y_off], outline=(0, 0, 0), width=2)

        img.save(str(path), 'JPEG', quality=90)
    except Exception as e:
        print(f" [JPEG error: {e}; writing CSV instead]", end='')
        df.to_csv(str(path), index=False)

# ═══════════════════════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════════════════════

SUPPLIERS = {
    'quantfeed':             generate_quantfeed,
    'northstar':             generate_northstar,
    'eurometrics':           generate_eurometrics,
    'asialink':              generate_asialink,
    'premium_fundamentals':  generate_premium_fundamentals,
    'emerging_edge':         generate_emerging_edge,
    'alpha_reports':         generate_alpha_reports,
    'snapshotdb':            generate_snapshotdb,
}

def print_summary():
    print("\n" + "=" * 90)
    print(f"{'FILE PATH':<60} {'ROWS':>10} {'SIZE':>10}")
    print("=" * 90)
    for path, rows, size in SUMMARY:
        short = path.replace(str(BASE_DIR) + '/', '')
        print(f"{short:<60} {rows:>10,} {size:>10}")
    print("=" * 90)
    print(f"Total files: {len(SUMMARY)}")
    print()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate synthetic financial test data")
    parser.add_argument('--supplier', type=str, default=None,
                        help=f"Run only one supplier: {', '.join(SUPPLIERS.keys())}")
    args = parser.parse_args()

    OUT_DIR.mkdir(parents=True, exist_ok=True)

    total_start = time.time()

    if args.supplier:
        if args.supplier not in SUPPLIERS:
            print(f"Unknown supplier '{args.supplier}'. Valid options: {', '.join(SUPPLIERS.keys())}")
            sys.exit(1)
        SUPPLIERS[args.supplier]()
    else:
        for name, fn in SUPPLIERS.items():
            print(f"\n{'='*60}")
            print(f"  Running supplier: {name.upper()}")
            print(f"{'='*60}")
            fn()

    total_elapsed = time.time() - total_start
    print(f"\nTotal elapsed: {total_elapsed:.1f}s ({total_elapsed/60:.1f} min)")
    print_summary()
