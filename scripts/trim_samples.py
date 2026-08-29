#!/usr/bin/env python3
"""
Trim existing sampled files to N rows for faster pipeline testing.
Overwrites in-place. Skips PDF/JPEG.
"""
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).parent.parent
SAMPLED_DIR = REPO_ROOT / "raw_data" / "sampled"
TRIM_TO = int(sys.argv[1]) if len(sys.argv) > 1 else 2000

CSV_SUPPLIERS = ["quantfeed", "northstar", "eurometrics", "premium_fundamentals", "emerging_edge"]
XML_SUPPLIERS = ["asialink"]


def trim_csv(path: Path, n: int):
    import pandas as pd
    df = pd.read_csv(path, dtype=str)
    if len(df) <= n:
        print(f"  SKIP {path.name} ({len(df)} rows <= {n})")
        return
    df.head(n).to_csv(path, index=False)
    print(f"  TRIM {path.name}: {len(df)} → {n} rows")


def trim_xml(path: Path, n: int):
    import xml.etree.ElementTree as ET
    tree = ET.parse(path)
    root = tree.getroot()
    records = list(root)
    if len(records) <= n:
        print(f"  SKIP {path.name} ({len(records)} records <= {n})")
        return
    for r in records[n:]:
        root.remove(r)
    ET.indent(root, space="  ")
    tree.write(str(path), encoding="utf-8", xml_declaration=True)
    print(f"  TRIM {path.name}: {len(records)} → {n} records")


for supplier in CSV_SUPPLIERS:
    d = SAMPLED_DIR / supplier
    if not d.exists():
        continue
    for f in sorted(d.glob("*.csv")):
        trim_csv(f, TRIM_TO)
    # Also trim .xlsx CSV counterparts
    for f in sorted(d.glob("*.xlsx")):
        # The xlsx files won't be used directly (CSV version is what gets uploaded),
        # just skip xlsx here since feed_pipeline uses the csv version
        pass

for supplier in XML_SUPPLIERS:
    d = SAMPLED_DIR / supplier
    if not d.exists():
        continue
    for f in sorted(d.glob("*.xml")):
        trim_xml(f, TRIM_TO)

print(f"\nDone — trimmed to {TRIM_TO} rows/records")
