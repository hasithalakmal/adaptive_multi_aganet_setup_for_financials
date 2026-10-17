"""
POST /api/v1/recommend  — ML-based pre-ingestion model + pattern recommendation.

Accepts a sample file (CSV or XLSX), profiles it with the same sample-derivable
features used in training, scores all 9 (model × pattern) candidates with the
fitted Ridge selector, and returns the ranked recommendation.

The selector is loaded once at startup from models/selector_best.pkl.
"""
import io
import pickle
import re
import tempfile
from pathlib import Path

import numpy as np
import pandas as pd
from fastapi import APIRouter, File, HTTPException, UploadFile
from pydantic import BaseModel

router = APIRouter()

_MODEL_PATH = Path(__file__).parent.parent / "models" / "selector_best.pkl"
_NUM_RE = re.compile(r"^-?[\d,]*\.?\d+$")
_CLEAN_HDR = re.compile(r"^[a-z][a-z0-9_]*$")
EXT_TO_FT = {"csv": "CSV", "xml": "XML", "xlsx": "XLSX", "xls": "XLSX",
             "pdf": "PDF", "jpg": "JPG", "jpeg": "JPG"}

_bundle = None


def _load_bundle():
    global _bundle
    if _bundle is None:
        if not _MODEL_PATH.exists():
            raise HTTPException(status_code=503, detail="Selector model not found — run ml_model training first.")
        with open(_MODEL_PATH, "rb") as f:
            _bundle = pickle.load(f)
    return _bundle


def _profile(df: pd.DataFrame, file_type: str) -> dict:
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
    hdr_clean = float(np.mean([1.0 if _CLEAN_HDR.match(str(c)) else 0.0 for c in cols])) if cols else 0.0
    pe, pti, po = empty / total, type_incon / total, ocr / total
    est = min(1.0, 0.5 * pti + 0.3 * po + 0.2 * pe)
    return {"file_type": file_type, "volume": n_rows, "n_columns": n_cols,
            "pct_empty": round(pe, 4), "pct_type_inconsistent": round(pti, 4),
            "pct_ocr_noise": round(po, 4), "header_cleanliness": round(hdr_clean, 4),
            "estimated_error_rate": round(est, 4)}


class CandidateScore(BaseModel):
    ai_model: str
    pattern: str
    predicted_score: float


class RecommendResponse(BaseModel):
    recommended_model: str
    recommended_pattern: str
    predicted_score: float
    note: str
    profile: dict
    ranking: list[CandidateScore]


@router.post("/recommend", response_model=RecommendResponse, tags=["recommend"])
async def recommend(file: UploadFile = File(...)):
    """
    Profile the uploaded sample file and return the recommended AI model and
    communication pattern for ingestion.

    Accepts CSV or XLSX. For other formats, profile the converted CSV that the
    File Manager produces.
    """
    bundle = _load_bundle()
    model_clf, FEATS, NUMERIC, CANDS = (
        bundle["model"], bundle["features"], bundle["numeric"], bundle["candidates"]
    )

    suffix = Path(file.filename or "file.csv").suffix.lower().lstrip(".")
    ft = EXT_TO_FT.get(suffix, "CSV")

    content = await file.read()
    try:
        if suffix in ("xlsx", "xls"):
            df = pd.read_excel(io.BytesIO(content), dtype=str).fillna("")
        else:
            df = pd.read_csv(io.BytesIO(content), dtype=str).fillna("")
    except Exception as exc:
        raise HTTPException(status_code=422, detail=f"Cannot parse file: {exc}")

    if df.empty:
        raise HTTPException(status_code=422, detail="File is empty.")

    feats = _profile(df, ft)

    rows = []
    for m, p in CANDS:
        x = {c: 0 for c in FEATS}
        for n in NUMERIC:
            x[n] = feats[n]
        x["volume"] = float(np.log1p(feats["volume"]))
        for key, val in [(f"ft_{feats['file_type']}", 1), (f"m_{m}", 1), (f"p_{p}", 1)]:
            if key in x:
                x[key] = val
        score = float(model_clf.predict(pd.DataFrame([x])[FEATS])[0])
        rows.append({"ai_model": m, "pattern": p, "predicted_score": round(score, 4)})

    ranking = sorted(rows, key=lambda r: r["predicted_score"], reverse=True)
    top = ranking[0]

    pattern_map = {"pipeline": "pipeline", "planner": "centralized_planner", "p2p": "peer_to_peer"}

    return RecommendResponse(
        recommended_model=top["ai_model"],
        recommended_pattern=pattern_map.get(top["pattern"], top["pattern"]),
        predicted_score=top["predicted_score"],
        note=(
            "predicted_score is a RELATIVE ranking signal, not a calibrated accuracy %. "
            "Ridge selector trained on 423 batches × 8 datasets; top-1 selection accuracy = 0.625."
        ),
        profile=feats,
        ranking=[CandidateScore(**r) for r in ranking],
    )
