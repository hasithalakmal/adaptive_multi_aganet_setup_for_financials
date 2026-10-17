#!/usr/bin/env python3
"""
Phase 4b — Consolidate all ML outputs into a single JSON for the dashboard "ML Insights" tab.
Writes to ml_model/data/ml_results.json AND copies to the frontend src/data/ for static import.
"""
import json
import shutil
from datetime import date
from pathlib import Path

import pandas as pd

BASE = Path(__file__).parent.parent
DATA = BASE / "data"
MODELS = BASE / "models"
RESEARCH = BASE.parent / "research_export"
FE_DATA = BASE.parent / "services" / "frontend" / "src" / "data"
FE_DATA.mkdir(parents=True, exist_ok=True)


def rows(csv):
    p = (csv)
    return pd.read_csv(p).to_dict(orient="records") if p.exists() else []


best_model = pd.read_csv(DATA / "descriptive_best_model.csv")
best_model.columns = ["ai_model", "weighted_accuracy"]
best_pattern = pd.read_csv(DATA / "descriptive_best_pattern.csv")
best_pattern.columns = ["pattern", "weighted_accuracy"]

cv = pd.read_csv(MODELS / "cv_results.csv")
chosen = cv[cv.target == "weighted_accuracy"].sort_values(
    ["top1_selection_acc", "mean_regret"], ascending=[False, True]).iloc[0]["algo"]

out = {
    "generated_at": str(date.today()),
    "scope": {"datasets": 8, "models": 3, "patterns": 3, "combos": 72,
              "training_rows": int(len(pd.read_csv(DATA / "training_table.csv")))},
    "best_model": best_model.round(4).to_dict(orient="records"),
    "best_pattern": best_pattern.round(4).to_dict(orient="records"),
    "conditioned": rows(DATA / "descriptive_conditioned.csv"),
    "cv_results": cv.to_dict(orient="records"),
    "chosen_algo": chosen,
    "feature_importance": rows(MODELS / "feature_importance.csv")[:12],
    "accuracy_by_model": rows(RESEARCH / "accuracy_by_model.csv"),
    "accuracy_by_pattern": rows(RESEARCH / "accuracy_by_pattern.csv"),
    "accuracy_by_model_pattern": rows(RESEARCH / "accuracy_by_model_pattern.csv"),
}

(DATA / "ml_results.json").write_text(json.dumps(out, indent=2, default=str))
shutil.copy(DATA / "ml_results.json", FE_DATA / "ml_results.json")
print(f"Wrote {DATA/'ml_results.json'}")
print(f"Copied to {FE_DATA/'ml_results.json'}")
print(f"chosen_algo={chosen} | training_rows={out['scope']['training_rows']}")
