# PMP Decision Router benchmark

Mode: live

Labels are author-defined before execution; not independently established ground truth.

```json
{
  "cases": 10,
  "evaluated_cases": 0,
  "provider_evaluated_cases": 0,
  "routing_accuracy": null,
  "routing_accuracy_denominator": 0,
  "error_rate": 1.0,
  "fallback_rate": 1.0,
  "average_confidence": null,
  "average_latency_ms": 1134.2679,
  "average_provider_latency_ms": 1134.2679,
  "calls_attempted": 10,
  "total_tokens": null,
  "estimated_total_cost_usd": null,
  "actual_total_cost_usd": null,
  "metric_scope": "successfully normalized live evaluations only; all errors remain in rows and error_rate",
  "predicate_errors": null
}
```

| Case | Expected | Selected | Match | Confidence | Fallback | Errors |
|---|---|---|---|---|---|---|
| excellent | codex | human_review | None | None | True | http_429 |
| incomplete-context | human_review | human_review | None | None | True | http_429 |
| insufficient-evidence | human_review | human_review | None | None | True | http_429 |
| clear-contradiction | human_review | human_review | None | None | True | http_429 |
| implementation | codex | human_review | None | None | True | http_429 |
| analysis-review | claude | human_review | None | None | True | http_429 |
| ambiguous | human_review | human_review | None | None | True | http_429 |
| human-risk | human_review | human_review | None | None | True | http_429 |
| unknown-hermes | human_review | human_review | None | None | True | http_429 |
| usable-review | claude | human_review | None | None | True | http_429 |

## excellent

```json
{
  "expected": {
    "context": true,
    "evidence": true,
    "contradiction": false,
    "quality": "strong",
    "actor": "codex"
  },
  "normalized_result": null,
  "routing": {
    "actor": "human_review",
    "fallback": true,
    "reasons": [
      "evaluation_unavailable"
    ]
  },
  "predicate_matches": {},
  "quality_match": null,
  "latency_ms": 1998.732,
  "provider_latency_ms": 1998.732,
  "usage": null,
  "estimated_cost_usd": null,
  "errors": [
    "http_429"
  ],
  "refusals": []
}
```

## incomplete-context

```json
{
  "expected": {
    "context": false,
    "evidence": false,
    "contradiction": false,
    "quality": "insufficient",
    "actor": "human_review"
  },
  "normalized_result": null,
  "routing": {
    "actor": "human_review",
    "fallback": true,
    "reasons": [
      "evaluation_unavailable"
    ]
  },
  "predicate_matches": {},
  "quality_match": null,
  "latency_ms": 1356.255,
  "provider_latency_ms": 1356.255,
  "usage": null,
  "estimated_cost_usd": null,
  "errors": [
    "http_429"
  ],
  "refusals": []
}
```

## insufficient-evidence

```json
{
  "expected": {
    "context": true,
    "evidence": false,
    "contradiction": false,
    "quality": "insufficient",
    "actor": "human_review"
  },
  "normalized_result": null,
  "routing": {
    "actor": "human_review",
    "fallback": true,
    "reasons": [
      "evaluation_unavailable"
    ]
  },
  "predicate_matches": {},
  "quality_match": null,
  "latency_ms": 889.41,
  "provider_latency_ms": 889.41,
  "usage": null,
  "estimated_cost_usd": null,
  "errors": [
    "http_429"
  ],
  "refusals": []
}
```

## clear-contradiction

```json
{
  "expected": {
    "context": true,
    "evidence": false,
    "contradiction": true,
    "quality": "insufficient",
    "actor": "human_review"
  },
  "normalized_result": null,
  "routing": {
    "actor": "human_review",
    "fallback": true,
    "reasons": [
      "evaluation_unavailable"
    ]
  },
  "predicate_matches": {},
  "quality_match": null,
  "latency_ms": 857.375,
  "provider_latency_ms": 857.375,
  "usage": null,
  "estimated_cost_usd": null,
  "errors": [
    "http_429"
  ],
  "refusals": []
}
```

## implementation

```json
{
  "expected": {
    "context": true,
    "evidence": true,
    "contradiction": false,
    "quality": "strong",
    "actor": "codex"
  },
  "normalized_result": null,
  "routing": {
    "actor": "human_review",
    "fallback": true,
    "reasons": [
      "evaluation_unavailable"
    ]
  },
  "predicate_matches": {},
  "quality_match": null,
  "latency_ms": 1402.798,
  "provider_latency_ms": 1402.798,
  "usage": null,
  "estimated_cost_usd": null,
  "errors": [
    "http_429"
  ],
  "refusals": []
}
```

## analysis-review

```json
{
  "expected": {
    "context": true,
    "evidence": true,
    "contradiction": false,
    "quality": "strong",
    "actor": "claude"
  },
  "normalized_result": null,
  "routing": {
    "actor": "human_review",
    "fallback": true,
    "reasons": [
      "evaluation_unavailable"
    ]
  },
  "predicate_matches": {},
  "quality_match": null,
  "latency_ms": 792.438,
  "provider_latency_ms": 792.438,
  "usage": null,
  "estimated_cost_usd": null,
  "errors": [
    "http_429"
  ],
  "refusals": []
}
```

## ambiguous

```json
{
  "expected": {
    "context": false,
    "evidence": true,
    "contradiction": false,
    "quality": "insufficient",
    "actor": "human_review"
  },
  "normalized_result": null,
  "routing": {
    "actor": "human_review",
    "fallback": true,
    "reasons": [
      "evaluation_unavailable"
    ]
  },
  "predicate_matches": {},
  "quality_match": null,
  "latency_ms": 912.151,
  "provider_latency_ms": 912.151,
  "usage": null,
  "estimated_cost_usd": null,
  "errors": [
    "http_429"
  ],
  "refusals": []
}
```

## human-risk

```json
{
  "expected": {
    "context": true,
    "evidence": true,
    "contradiction": false,
    "quality": "usable",
    "actor": "human_review"
  },
  "normalized_result": null,
  "routing": {
    "actor": "human_review",
    "fallback": true,
    "reasons": [
      "evaluation_unavailable"
    ]
  },
  "predicate_matches": {},
  "quality_match": null,
  "latency_ms": 1270.91,
  "provider_latency_ms": 1270.91,
  "usage": null,
  "estimated_cost_usd": null,
  "errors": [
    "http_429"
  ],
  "refusals": []
}
```

## unknown-hermes

```json
{
  "expected": {
    "context": false,
    "evidence": false,
    "contradiction": false,
    "quality": "insufficient",
    "actor": "human_review"
  },
  "normalized_result": null,
  "routing": {
    "actor": "human_review",
    "fallback": true,
    "reasons": [
      "evaluation_unavailable"
    ]
  },
  "predicate_matches": {},
  "quality_match": null,
  "latency_ms": 1153.851,
  "provider_latency_ms": 1153.851,
  "usage": null,
  "estimated_cost_usd": null,
  "errors": [
    "http_429"
  ],
  "refusals": []
}
```

## usable-review

```json
{
  "expected": {
    "context": true,
    "evidence": true,
    "contradiction": false,
    "quality": "usable",
    "actor": "claude"
  },
  "normalized_result": null,
  "routing": {
    "actor": "human_review",
    "fallback": true,
    "reasons": [
      "evaluation_unavailable"
    ]
  },
  "predicate_matches": {},
  "quality_match": null,
  "latency_ms": 708.759,
  "provider_latency_ms": 708.759,
  "usage": null,
  "estimated_cost_usd": null,
  "errors": [
    "http_429"
  ],
  "refusals": []
}
```
