# Research Note 03 — Deployment / Inference Artifact

**Phase:** 4 · **Date:** 2026-10-16 · **Script:** `scripts/recommend.py` · **Model:** `models/selector_best.pkl`

## Objective
Given a *new* supplier's sample file, recommend the AI model + communication pattern before any
ingestion run.

## Method
1. **Profile** the sample with the same sample-derivable features used in training
   (file_type, volume, n_columns, pct_empty, pct_type_inconsistent, pct_ocr_noise,
   header_cleanliness, estimated_error_rate).
2. **Score** all 9 (model × pattern) candidates with the fitted Ridge selector.
3. **Rank** and return the argmax plus the full ranked table.

## Demonstration
Small clean CSVs (eurometrics / emerging 2,000 rows) → recommends **gpt-oss-20b + p2p**, matching
the descriptive finding that gpt-oss-20b + p2p dominates at low/medium volume. The full ranking
cleanly separates the three models (gptoss ≫ gptoss120 ≫ qwen).

## Decisions & rationale
- **Output is a relative ranking signal, not a calibrated accuracy %** (R²≈0) — surfaced explicitly
  in the CLI output so downstream users don't misread the score.
- **Profiler parity:** inference uses the identical feature computation as training to avoid
  train/serve skew. For non-CSV sources (XML/XLSX/PDF/JPG), production should profile the *converted
  CSV* the File Manager already produces, keeping one code path.

## Next (production integration, optional)
- Wrap as `POST /recommend` in the Multi-Agent Module; call it from the "AI-powered ingestion" UI to
  pre-select model + pattern for an uploaded file.

## Limitations
- Profiler demo reads CSV/XLSX directly; other formats rely on the converted CSV in deployment.
- Recommendation inherits the selector's small-data variance (see Note 02).
