#!/usr/bin/env python3
"""
Phase 4 — Inference: recommend AI model + communication pattern for a NEW sample file.

Usage:  python recommend.py <sample.csv>
Profiles the file (same features as training, sample-derivable only), scores all 9
(model x pattern) candidates with the fitted selector, prints the ranked recommendation.
"""
import re
import sys
import pickle
from pathlib import Path

import numpy as np
import pandas as pd

BASE = Path(__file__).parent.parent
_NUM_RE = re.compile(r"^-?[\d,]*\.?\d+$")
_CLEAN_HDR = re.compile(r"^[a-z][a-z0-9_]*$")
EXT_TO_FT = {"csv": "CSV", "xml": "XML", "xlsx": "XLSX", "xls": "XLSX",
             "pdf": "PDF", "jpg": "JPG", "jpeg": "JPG"}


def profile_file(path: Path) -> dict:
    ext = path.suffix.lower().lstrip(".")
    ft = EXT_TO_FT.get(ext, "CSV")
    if ext in ("csv",):
        df = pd.read_csv(path, dtype=str).fillna("")
    elif ext in ("xlsx", "xls"):
        df = pd.read_excel(path, dtype=str).fillna("")
    else:
        raise SystemExit(f"Profiler demo supports CSV/XLSX; got .{ext}. "
                         f"(In production, profile the converted CSV the File Manager produces.)")
    cols = list(df.columns)
    n_rows, n_cols = len(df), len(cols)
    total = n_rows * n_cols or 1
    empty = type_incon = ocr = 0
    for c in cols:
        s = df[c].astype(str)
        blank = s.str.strip().isin(["", "None", "nan", "NaN"])
        empty += int(blank.sum())
        nb = s[~blank]
        if len(nb):
            isnum = nb.str.strip().str.match(_NUM_RE)
            type_incon += int((isnum != (isnum.mean() >= 0.5)).sum())
            ocr += int(nb.str.contains(r"[\[\]{}|~^`]|[a-z][A-Z]|[A-Z]{2}[a-z]", regex=True).sum())
    hdr_clean = float(np.mean([1.0 if _CLEAN_HDR.match(str(c)) else 0.0 for c in cols])) if cols else 0
    pe, pti, po = empty / total, type_incon / total, ocr / total
    est = min(1.0, 0.5 * pti + 0.3 * po + 0.2 * pe)
    return {"file_type": ft, "volume": n_rows, "n_columns": n_cols,
            "pct_empty": round(pe, 4), "pct_type_inconsistent": round(pti, 4),
            "pct_ocr_noise": round(po, 4), "header_cleanliness": round(hdr_clean, 4),
            "estimated_error_rate": round(est, 4)}


def main():
    if len(sys.argv) < 2:
        raise SystemExit("usage: recommend.py <sample.csv|xlsx>")
    bundle = pickle.load(open(BASE / "models" / "selector_best.pkl", "rb"))
    model, FEATS, NUMERIC, CANDS = bundle["model"], bundle["features"], bundle["numeric"], bundle["candidates"]

    feats = profile_file(Path(sys.argv[1]))
    print("Profiled sample:")
    for k, v in feats.items():
        print(f"  {k:24s} {v}")

    rows = []
    for m, p in CANDS:
        x = {c: 0 for c in FEATS}
        for n in NUMERIC:
            x[n] = feats[n]
        x["volume"] = np.log1p(feats["volume"])
        for key, val in [(f"ft_{feats['file_type']}", 1), (f"m_{m}", 1), (f"p_{p}", 1)]:
            if key in x:
                x[key] = val
        score = float(model.predict(pd.DataFrame([x])[FEATS])[0])
        rows.append({"ai_model": m, "pattern": p, "predicted_score": round(score, 4)})
    rank = pd.DataFrame(rows).sort_values("predicted_score", ascending=False).reset_index(drop=True)

    top = rank.iloc[0]
    print(f"\n>>> RECOMMENDATION: ai_model = {top.ai_model}  |  pattern = {top.pattern}"
          f"  (predicted score {top.predicted_score})")
    print("\nFull ranking (predict-then-rank):")
    print(rank.to_string(index=False))
    print("\nNote: predicted_score is a RELATIVE ranking signal (not a calibrated accuracy %).")


if __name__ == "__main__":
    main()
