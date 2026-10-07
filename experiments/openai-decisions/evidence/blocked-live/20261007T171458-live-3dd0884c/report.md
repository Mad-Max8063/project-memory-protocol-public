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
  "average_latency_ms": 0.0186,
  "average_provider_latency_ms": null,
  "calls_attempted": 0,
  "total_tokens": 0,
  "estimated_total_cost_usd": 0.0,
  "actual_total_cost_usd": null,
  "metric_scope": "successfully normalized live evaluations only; all errors remain in rows and error_rate",
  "predicate_errors": null
}
```

| Case | Expected | Selected | Match | Confidence | Fallback | Errors |
|---|---|---|---|---|---|---|
| excellent | codex | human_review | None | None | True | missing_api_key |
| incomplete-context | human_review | human_review | None | None | True | missing_api_key |
| insufficient-evidence | human_review | human_review | None | None | True | missing_api_key |
| clear-contradiction | human_review | human_review | None | None | True | missing_api_key |
| implementation | codex | human_review | None | None | True | missing_api_key |
| analysis-review | claude | human_review | None | None | True | missing_api_key |
| ambiguous | human_review | human_review | None | None | True | missing_api_key |
| human-risk | human_review | human_review | None | None | True | missing_api_key |
| unknown-hermes | human_review | human_review | None | None | True | missing_api_key |
| usable-review | claude | human_review | None | None | True | missing_api_key |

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
  "latency_ms": 0.026,
  "provider_latency_ms": null,
  "usage": null,
  "estimated_cost_usd": 0.0,
  "errors": [
    "missing_api_key"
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
  "latency_ms": 0.021,
  "provider_latency_ms": null,
  "usage": null,
  "estimated_cost_usd": 0.0,
  "errors": [
    "missing_api_key"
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
  "latency_ms": 0.018,
  "provider_latency_ms": null,
  "usage": null,
  "estimated_cost_usd": 0.0,
  "errors": [
    "missing_api_key"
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
  "latency_ms": 0.017,
  "provider_latency_ms": null,
  "usage": null,
  "estimated_cost_usd": 0.0,
  "errors": [
    "missing_api_key"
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
  "latency_ms": 0.018,
  "provider_latency_ms": null,
  "usage": null,
  "estimated_cost_usd": 0.0,
  "errors": [
    "missing_api_key"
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
  "latency_ms": 0.018,
  "provider_latency_ms": null,
  "usage": null,
  "estimated_cost_usd": 0.0,
  "errors": [
    "missing_api_key"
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
  "latency_ms": 0.017,
  "provider_latency_ms": null,
  "usage": null,
  "estimated_cost_usd": 0.0,
  "errors": [
    "missing_api_key"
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
  "latency_ms": 0.017,
  "provider_latency_ms": null,
  "usage": null,
  "estimated_cost_usd": 0.0,
  "errors": [
    "missing_api_key"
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
  "latency_ms": 0.017,
  "provider_latency_ms": null,
  "usage": null,
  "estimated_cost_usd": 0.0,
  "errors": [
    "missing_api_key"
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
  "latency_ms": 0.017,
  "provider_latency_ms": null,
  "usage": null,
  "estimated_cost_usd": 0.0,
  "errors": [
    "missing_api_key"
  ],
  "refusals": []
}
```
