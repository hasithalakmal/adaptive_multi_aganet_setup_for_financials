#!/usr/bin/env python3
"""
Create 10K-row sampled versions of large supplier data files.
Samples are stored in raw_data/sampled/<supplier>/ with identical filenames.
PDF and JPEG files are copied unchanged (already small).
"""
import shutil
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).parent.parent
SRC_DIR = REPO_ROOT / "raw_data" / "generated"
DST_DIR = REPO_ROOT / "raw_data" / "sampled"

SAMPLE_N = 10_000
SEED = 42

# Suppliers with large CSV files → pandas sample
CSV_SUPPLIERS = ["quantfeed", "northstar", "eurometrics"]

# XML supplier → parse and slice first N records
XML_SUPPLIERS = ["asialink"]

# XLSX suppliers → pandas sample
XLSX_SUPPLIERS = ["premium_fundamentals", "emerging_edge"]

# Small files → copy as-is
COPY_SUPPLIERS = ["alpha_reports", "snapshotdb"]


def sample_csv(src: Path, dst: Path, n: int, seed: int) -> int:
    import pandas as pd
    df = pd.read_csv(src, dtype=str, nrows=None)
    actual = min(n, len(df))
    sampled = df.sample(n=actual, random_state=seed) if len(df) > n else df
    dst.parent.mkdir(parents=True, exist_ok=True)
    sampled.to_csv(dst, index=False)
    return actual


def sample_xlsx(src: Path, dst: Path, n: int, seed: int) -> int:
    import pandas as pd
    # Read only first n rows — avoids loading entire 175MB file
    df = pd.read_excel(src, dtype=str, nrows=n)
    actual = len(df)
    dst.parent.mkdir(parents=True, exist_ok=True)
    # Save as both CSV (for direct use) and XLSX (to preserve original extension)
    df.to_csv(dst.with_suffix(".csv"), index=False)
    df.to_excel(dst, index=False)
    return actual


def sample_xml(src: Path, dst: Path, n: int) -> int:
    """Keep first N <record> elements from XML."""
    import xml.etree.ElementTree as ET
    tree = ET.parse(src)
    root = tree.getroot()
    records = list(root)
    total = len(records)
    keep = min(n, total)
    # Remove excess children in-place
    for r in records[keep:]:
        root.remove(r)
    dst.parent.mkdir(parents=True, exist_ok=True)
    ET.indent(root, space="  ")
    tree.write(str(dst), encoding="utf-8", xml_declaration=True)
    return keep


def copy_file(src: Path, dst: Path) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)


def main():
    import logging
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    log = logging.getLogger(__name__)

    log.info(f"Source: {SRC_DIR}")
    log.info(f"Dest:   {DST_DIR}")
    log.info(f"Sample size: {SAMPLE_N:,} rows per file")

    # Check pandas + openpyxl available
    try:
        import pandas as pd  # noqa
        import openpyxl  # noqa
    except ImportError as e:
        log.error(f"Missing dependency: {e}. Run: pip install pandas openpyxl")
        sys.exit(1)

    total_files = 0

    for supplier in CSV_SUPPLIERS:
        src_supplier = SRC_DIR / supplier
        dst_supplier = DST_DIR / supplier
        for src_file in sorted(src_supplier.glob("*.csv")):
            dst_file = dst_supplier / src_file.name
            if dst_file.exists():
                log.info(f"[SKIP] {supplier}/{src_file.name} (already exists)")
                continue
            log.info(f"[CSV]  {supplier}/{src_file.name} → sampling {SAMPLE_N:,} rows …")
            n = sample_csv(src_file, dst_file, SAMPLE_N, SEED)
            log.info(f"       → {n:,} rows written")
            total_files += 1

    for supplier in XLSX_SUPPLIERS:
        src_supplier = SRC_DIR / supplier
        dst_supplier = DST_DIR / supplier
        for src_file in sorted(src_supplier.glob("*.xlsx")):
            dst_file = dst_supplier / src_file.name
            if dst_file.exists():
                log.info(f"[SKIP] {supplier}/{src_file.name} (already exists)")
                continue
            log.info(f"[XLSX] {supplier}/{src_file.name} → sampling {SAMPLE_N:,} rows …")
            n = sample_xlsx(src_file, dst_file, SAMPLE_N, SEED)
            log.info(f"       → {n:,} rows written")
            total_files += 1

    for supplier in XML_SUPPLIERS:
        src_supplier = SRC_DIR / supplier
        dst_supplier = DST_DIR / supplier
        for src_file in sorted(src_supplier.glob("*.xml")):
            dst_file = dst_supplier / src_file.name
            if dst_file.exists():
                log.info(f"[SKIP] {supplier}/{src_file.name} (already exists)")
                continue
            log.info(f"[XML]  {supplier}/{src_file.name} → keeping first {SAMPLE_N:,} records …")
            n = sample_xml(src_file, dst_file, SAMPLE_N)
            log.info(f"       → {n:,} records written")
            total_files += 1

    for supplier in COPY_SUPPLIERS:
        src_supplier = SRC_DIR / supplier
        dst_supplier = DST_DIR / supplier
        for src_file in sorted(src_supplier.iterdir()):
            if src_file.is_file():
                dst_file = dst_supplier / src_file.name
                if dst_file.exists():
                    log.info(f"[SKIP] {supplier}/{src_file.name} (already exists)")
                    continue
                log.info(f"[COPY] {supplier}/{src_file.name}")
                copy_file(src_file, dst_file)
                total_files += 1

    log.info(f"\nDone — {total_files} new file(s) written to {DST_DIR}")


if __name__ == "__main__":
    main()
