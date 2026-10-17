# Research Notes Index — ML Model Selection Study

Paste-ready notes for the research paper. Each note: objective, method, decisions + rationale, results, limitations.

| Note | Phase | Topic | Paper section |
|---|---|---|---|
| [01_features.md](01_features.md) | 1 | Feature engineering, leakage control, proxy validation (r=0.705) | Methodology — Data & Features |
| [02_model_analysis.md](02_model_analysis.md) | 2 | Best AI model: overall + conditioned on volume/issues (RQ1) | Results — RQ1 |
| [03_pattern_analysis.md](03_pattern_analysis.md) | 2 | Best communication pattern: overall + conditioned + interaction (RQ2) | Results — RQ2 |
| [04_selection_training.md](04_selection_training.md) | 3 | Selection model design: predict-then-rank, features, 3 algorithms, LOGO CV (RQ3) | Methodology — ML Selector |
| [05_selection_results.md](05_selection_results.md) | 3 | Selection model results: Ridge chosen (top-1 0.625), feature importance (RQ3) | Results — RQ3 |
| [03_deployment.md](03_deployment.md) | 4 | `recommend.py` + `/recommend` endpoint inference artifact | System — Deployment |
| [99_paper_outline.md](99_paper_outline.md) | 9 | Full paper outline stitching all notes into sections | Master outline |

## Headline results
- **Best overall:** model = gpt-oss-20b (0.60 weighted acc, $0.21/run); pattern = p2p (0.433).
- **Conditional:** gpt-oss-120b + planner wins at *high volume* (0.68) → motivates a selector.
- **Best combo:** gpt-oss-120b + planner (0.680 macro); best cost-adjusted: gpt-oss-20b + p2p (0.663, ~7× cheaper).
- **Selector:** Ridge regression, predict-then-rank, **top-1 selection accuracy 0.625** (5/8 datasets), regret 0.11, via leave-one-dataset-out CV. Beats Random Forest (0.25) & Gradient Boosting (0.375).
- **Key nuance:** point-prediction R²≈0 but *ranking* selects well — decision quality ≠ value estimation.

## Reproduce
```bash
cd ml_model
./.venv/bin/python scripts/01_build_training_table.py     # -> data/training_table.csv
./.venv/bin/python scripts/02_analysis_and_models.py      # -> descriptive + models + cv_results
./.venv/bin/python scripts/03_export_dashboard_json.py    # -> data/ml_results.json + frontend copy
./.venv/bin/python scripts/recommend.py <sample.csv>      # -> recommendation for new file
# or via API:
curl -X POST http://localhost:8005/api/v1/recommend \
  -F "file=@<sample.csv>"
```

## Deferred (Phase 5, needs new data)
- Per-agent model selection (requires per-agent logging + mixed-model experiment).
- Large-volume regime validation (generated data 250K–1M rows).
- Repeated trials for noise estimate.
