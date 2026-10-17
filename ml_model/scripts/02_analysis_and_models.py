#!/usr/bin/env python3
"""
Phase 2 (descriptive: best model & pattern, overall + conditioned on volume / data-issues)
Phase 3 (selection model: predict-then-rank; 3 sklearn regressors; leave-one-dataset-out CV;
         pick the best algorithm by top-1 selection accuracy; export importances + fitted model).
"""
import pickle
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import Ridge
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.model_selection import LeaveOneGroupOut
from sklearn.metrics import mean_absolute_error, r2_score

BASE = Path(__file__).parent.parent
DATA = BASE / "data"
MODELS = BASE / "models"
MODELS.mkdir(exist_ok=True)

df = pd.read_csv(DATA / "training_table.csv")
NUMERIC = ["volume", "n_columns", "pct_empty", "pct_type_inconsistent",
           "pct_ocr_noise", "header_cleanliness", "estimated_error_rate"]
CANDIDATES = [(m, p) for m in ["gptoss", "gptoss120", "qwen"]
              for p in ["pipeline", "planner", "p2p"]]

# ── Phase 2: descriptive analysis ────────────────────────────────────────────────
def best_by(group_col, frame):
    g = frame.groupby(group_col)["weighted_accuracy"].mean().sort_values(ascending=False)
    return g

print("=" * 70, "\nPHASE 2 — DESCRIPTIVE\n", "=" * 70, sep="")
overall_model = best_by("ai_model", df)
overall_pat = best_by("pattern", df)
print("\nOverall best MODEL (mean weighted acc):\n", overall_model.round(3).to_string())
print("\nOverall best PATTERN:\n", overall_pat.round(3).to_string())

def tertile(frame, col):
    # rank-based so heavily-discrete columns (e.g. volume ∈ {453,2000,10000}) still split into 3
    r = frame[col].rank(method="first")
    return pd.cut(r, 3, labels=["low", "med", "high"])

df["vol_bucket"] = tertile(df, "volume")
df["issue_bucket"] = tertile(df, "estimated_error_rate")

rows = []
for dim, bucket in [("volume", "vol_bucket"), ("issues", "issue_bucket")]:
    for b in df[bucket].cat.categories:
        sub = df[df[bucket] == b]
        bm = best_by("ai_model", sub)
        bp = best_by("pattern", sub)
        rows.append({"dimension": dim, "bucket": b, "n": len(sub),
                     "best_model": bm.index[0], "best_model_acc": round(bm.iloc[0], 3),
                     "best_pattern": bp.index[0], "best_pattern_acc": round(bp.iloc[0], 3)})
cond = pd.DataFrame(rows)
cond.to_csv(DATA / "descriptive_conditioned.csv", index=False)
print("\nConditioned best model/pattern (volume & data-issue strata):\n", cond.to_string(index=False))
overall_model.round(4).to_csv(DATA / "descriptive_best_model.csv")
overall_pat.round(4).to_csv(DATA / "descriptive_best_pattern.csv")

# ── Phase 3: selection model (predict-then-rank) ─────────────────────────────────
def make_X(frame):
    X = frame[NUMERIC].copy()
    X["volume"] = np.log1p(X["volume"])
    X = pd.concat([X,
                   pd.get_dummies(frame["file_type"], prefix="ft"),
                   pd.get_dummies(frame["ai_model"], prefix="m"),
                   pd.get_dummies(frame["pattern"], prefix="p")], axis=1)
    return X

X_all = make_X(df)
FEATURE_COLS = X_all.columns.tolist()
groups = df["base_supplier"].values

def eval_algo(name, est, target):
    logo = LeaveOneGroupOut()
    y = df[target].values
    preds = np.zeros(len(df))
    top1 = 0; regrets = []; n_folds = 0
    for tr, te in logo.split(X_all, y, groups):
        est.fit(X_all.iloc[tr], y[tr])
        preds[te] = est.predict(X_all.iloc[te])
        # selection at the held-out dataset level
        held = df.iloc[te].copy(); held["_pred"] = preds[te]
        pred_rank = held.groupby(["ai_model", "pattern"])["_pred"].mean()
        actual_rank = held.groupby(["ai_model", "pattern"])["weighted_accuracy"].mean()
        pick = pred_rank.idxmax(); oracle = actual_rank.idxmax()
        top1 += int(pick == oracle)
        regrets.append(actual_rank.max() - actual_rank.loc[pick])
        n_folds += 1
    return {"algo": name, "target": target,
            "pred_MAE": round(mean_absolute_error(y, preds), 4),
            "pred_R2": round(r2_score(y, preds), 3),
            "top1_selection_acc": round(top1 / n_folds, 3),
            "mean_regret": round(float(np.mean(regrets)), 4),
            "folds": n_folds}

ALGOS = {
    "Ridge": Ridge(alpha=1.0),
    "RandomForest": RandomForestRegressor(n_estimators=300, max_depth=6,
                                          min_samples_leaf=3, random_state=42),
    "GradientBoosting": GradientBoostingRegressor(n_estimators=200, max_depth=3,
                                                  learning_rate=0.05, random_state=42),
}
print("\n" + "=" * 70, "\nPHASE 3 — SELECTION MODELS (leave-one-dataset-out CV)\n", "=" * 70, sep="")
results = []
for target in ["weighted_accuracy", "utility"]:
    for name, est in ALGOS.items():
        from sklearn.base import clone
        results.append(eval_algo(name, clone(est), target))
res = pd.DataFrame(results)
res.to_csv(MODELS / "cv_results.csv", index=False)
print(res.to_string(index=False))

# pick best algorithm on ACCURACY target by top-1 selection accuracy (tie-break: regret)
acc_res = res[res.target == "weighted_accuracy"].sort_values(
    ["top1_selection_acc", "mean_regret"], ascending=[False, True])
best_name = acc_res.iloc[0]["algo"]
print(f"\n>>> BEST SELECTION ALGORITHM (accuracy target): {best_name}")

# fit best on all data, export + feature importance
from sklearn.base import clone
best = clone(ALGOS[best_name]); best.fit(X_all, df["weighted_accuracy"].values)
pickle.dump({"model": best, "features": FEATURE_COLS, "numeric": NUMERIC,
             "candidates": CANDIDATES, "algo": best_name},
            open(MODELS / "selector_best.pkl", "wb"))
if hasattr(best, "feature_importances_"):
    fi = pd.DataFrame({"feature": FEATURE_COLS, "importance": best.feature_importances_}) \
        .sort_values("importance", ascending=False)
    fi.to_csv(MODELS / "feature_importance.csv", index=False)
    print("\nTop feature importances:\n", fi.head(10).to_string(index=False))
elif hasattr(best, "coef_"):
    fi = pd.DataFrame({"feature": FEATURE_COLS, "coef": best.coef_}) \
        .reindex(best.coef_.argsort()[::-1])
    fi.to_csv(MODELS / "feature_importance.csv", index=False)
    print("\nTop coefficients:\n", fi.head(10).to_string(index=False))

print("\nSaved: models/selector_best.pkl, cv_results.csv, feature_importance.csv")
