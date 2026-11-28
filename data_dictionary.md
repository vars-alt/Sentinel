# Data Dictionary

| Field | Description |
|---|---|
| `request_rate_1m` | Requests observed per rolling minute |
| `endpoint` | Endpoint category |
| `http_status` | HTTP response code |
| `payload_entropy` | Approximate entropy feature |
| `latency_ms` | Request latency |
| `payload_bytes` | Payload size |
| `auth_failures_5m` | Auth failures per rolling five minutes |
| `unique_tokens_1m` | Unique token-like strings per rolling minute |
| `technique` | Synthetic scenario metadata, excluded from inputs |
| `framework_id` | Source metadata, excluded from inputs |
| `label` | 0 benign, 1 suspicious |

All values are synthetic.
