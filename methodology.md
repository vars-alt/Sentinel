# Methodology

Sentinel is a binary classifier for synthetic telemetry in a controlled AI-service lab (`0` benign, `1` suspicious). Numeric features are imputed and standardized; endpoint category is imputed and one-hot encoded. `technique` and `framework_id` are excluded from model input because they may encode the simulated label-generation scenario.

A stratified test split is held out. A validation split within training data selects among a prior Dummy baseline, Logistic Regression and HistGradientBoosting using F1. The selected pipeline is retrained on the full training partition and evaluated on the test split. Preprocessing is fitted inside the pipeline. Metrics include accuracy, balanced accuracy, precision, recall, F1, ROC-AUC and average precision. Misclassified examples and exploratory permutation importance are exported.

Synthetic feature correlations are intentionally present and make this a software/workflow demonstration, not a performance claim. Real evaluations should include temporal/environmental holdouts, realistic prevalence and cost-informed thresholds.
