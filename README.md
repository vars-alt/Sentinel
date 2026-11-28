# Sentinel — ML-Based Detection of Suspicious Activity in AI Services

**Sentinel is a defensive ML pipeline for classifying suspicious API activity in a controlled AI-service security lab.** It is the detection component in the broader **The Range → Sentinel → Mirage → Aegis** project progression: telemetry generation, detection, robustness evaluation and defensive hardening. This repo is a standalone, runnable demonstration and includes synthetic telemetry.

## What it does
- Validates telemetry and excludes label-adjacent metadata (`technique`, `framework_id`) from model features.
- Uses stratified train/test splitting and training-only preprocessing.
- Compares a prior Dummy baseline, Logistic Regression and HistGradientBoosting.
- Reports precision, recall, F1, balanced accuracy, ROC-AUC, PR-AUC and confusion matrix.
- Exports a fitted pipeline, metrics, confusion matrix, error-analysis CSV and permutation importance.
- Supports CSV inference with a saved model.

## Dataset and features
The included 5,000-row dataset is **synthetic** and generated reproducibly by `sentinel/generate_data.py`; it is not real service telemetry or a benchmark. Features: `request_rate_1m`, `endpoint`, `http_status`, `payload_entropy`, `latency_ms`, `payload_bytes`, `auth_failures_5m`, `unique_tokens_1m`. `label` is 0 (benign) or 1 (suspicious). `technique` and `framework_id` are metadata, not inputs.

## Quick start (Python 3.10+)
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate | macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python -m sentinel.generate_data --output data/telemetry.csv --rows 5000
python -m sentinel.train --data data/telemetry.csv --output artifacts
python -m sentinel.predict --model artifacts/sentinel_model.joblib --input data/sample_inference.csv
pytest
```
Run commands from the repository root.

## Structure
- `sentinel/`: data validation, generator, training/evaluation, prediction CLI
- `data/`: synthetic dataset and example inference records
- `docs/`: methodology, data dictionary and limitations
- `tests/`: basic tests

## Training outputs
`artifacts/sentinel_model.joblib`, `metrics.json`, `confusion_matrix.png`, `error_analysis.csv`, and `feature_importance.csv`.

## Evaluation caveats
This is a portfolio demonstration, not a validated production detector. The synthetic generator intentionally introduces class-correlated patterns; scores can be artificially strong. A real evaluation needs realistic prevalence, verified labels, temporal and environment-separated holdouts, calibration, monitoring, privacy review and threshold decisions informed by operational costs.

## Scope
Sentinel is for defensive analysis of labelled telemetry in a controlled lab. It does not include exploit code. The Range integration is a planned next step; the included dataset is generated locally. Mirage and Aegis are separate projects.

## License
MIT; see `LICENSE`.
