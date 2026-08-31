# Results provenance

`experiments_summary.csv` and `experiments_summary.json` are line-ending-normalized copies of the aggregate exports retained in the private project archive. They contain no report text, image identifiers, per-sample predictions, or patient-level records.

The raw exports preserve two historical quirks for auditability:

- `F1-Radgraph-partial` is recorded as `0.0`, but RadGraph was not successfully reproduced. The zeros are unavailable-value placeholders and must not be interpreted as model performance.
- The `ablation_sk1`, `ablation_sk3`, and `ablation_sk5` rows are identical. They are not treated as a valid top-k ablation without a new run that verifies parameter propagation and cache isolation.

`verified_metrics.json` provides the smaller, interpretation-safe subset used by the README and summary script. It keeps the original numeric precision and states the selection rule explicitly.
