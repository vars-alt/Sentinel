# Limitations

- Synthetic data, not real deployment telemetry.
- The generator intentionally correlates some features with labels; scores may be artificially strong.
- Random stratified splitting is illustrative; real-world evaluation should use temporal and environment-separated holdouts.
- Labels are simulated and do not capture all classification ambiguity.
- Default classifier threshold is not operationally calibrated.
- Permutation importance can be unstable with correlated features.
- Privacy, collection, retention, monitoring, calibration and escalation policies are outside this demo.
