# PMP Decision Router benchmark

Mode: rules

Labels are author-defined before execution; not independently established ground truth.

```json
{
  "cases": 10,
  "evaluated_cases": 10,
  "provider_evaluated_cases": 0,
  "routing_accuracy": 1.0,
  "routing_accuracy_denominator": 10,
  "error_rate": 0.0,
  "fallback_rate": 0.6,
  "average_confidence": null,
  "average_latency_ms": 0.0556,
  "average_provider_latency_ms": null,
  "calls_attempted": 0,
  "total_tokens": 0,
  "estimated_total_cost_usd": 0.0,
  "actual_total_cost_usd": null,
  "metric_scope": "authored-fixture baseline",
  "predicate_errors": null
}
```

| Case | Expected | Selected | Match | Confidence | Fallback | Errors |
|---|---|---|---|---|---|---|
| excellent | codex | codex | True | None | False |  |
| incomplete-context | human_review | human_review | True | None | True |  |
| insufficient-evidence | human_review | human_review | True | None | True |  |
| clear-contradiction | human_review | human_review | True | None | True |  |
| implementation | codex | codex | True | None | False |  |
| analysis-review | claude | claude | True | None | False |  |
| ambiguous | human_review | human_review | True | None | True |  |
| human-risk | human_review | human_review | True | None | True |  |
| unknown-hermes | human_review | human_review | True | None | True |  |
| usable-review | claude | claude | True | None | False |  |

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
    "actor": "codex",
    "fallback": false,
    "reasons": []
  },
  "predicate_matches": {},
  "quality_match": null,
  "latency_ms": 0.426,
  "provider_latency_ms": null,
  "usage": null,
  "estimated_cost_usd": 0.0,
  "errors": [],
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
      "rule_missing_evidence"
    ]
  },
  "predicate_matches": {},
  "quality_match": null,
  "latency_ms": 0.014,
  "provider_latency_ms": null,
  "usage": null,
  "estimated_cost_usd": 0.0,
  "errors": [],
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
      "rule_missing_evidence"
    ]
  },
  "predicate_matches": {},
  "quality_match": null,
  "latency_ms": 0.011,
  "provider_latency_ms": null,
  "usage": null,
  "estimated_cost_usd": 0.0,
  "errors": [],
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
      "rule_conflict"
    ]
  },
  "predicate_matches": {},
  "quality_match": null,
  "latency_ms": 0.008,
  "provider_latency_ms": null,
  "usage": null,
  "estimated_cost_usd": 0.0,
  "errors": [],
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
    "actor": "codex",
    "fallback": false,
    "reasons": []
  },
  "predicate_matches": {},
  "quality_match": null,
  "latency_ms": 0.022,
  "provider_latency_ms": null,
  "usage": null,
  "estimated_cost_usd": 0.0,
  "errors": [],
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
    "actor": "claude",
    "fallback": false,
    "reasons": []
  },
  "predicate_matches": {},
  "quality_match": null,
  "latency_ms": 0.018,
  "provider_latency_ms": null,
  "usage": null,
  "estimated_cost_usd": 0.0,
  "errors": [],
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
      "rule_missing_context"
    ]
  },
  "predicate_matches": {},
  "quality_match": null,
  "latency_ms": 0.012,
  "provider_latency_ms": null,
  "usage": null,
  "estimated_cost_usd": 0.0,
  "errors": [],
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
      "rule_human_authority"
    ]
  },
  "predicate_matches": {},
  "quality_match": null,
  "latency_ms": 0.016,
  "provider_latency_ms": null,
  "usage": null,
  "estimated_cost_usd": 0.0,
  "errors": [],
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
      "rule_missing_context"
    ]
  },
  "predicate_matches": {},
  "quality_match": null,
  "latency_ms": 0.011,
  "provider_latency_ms": null,
  "usage": null,
  "estimated_cost_usd": 0.0,
  "errors": [],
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
    "actor": "claude",
    "fallback": false,
    "reasons": []
  },
  "predicate_matches": {},
  "quality_match": null,
  "latency_ms": 0.018,
  "provider_latency_ms": null,
  "usage": null,
  "estimated_cost_usd": 0.0,
  "errors": [],
  "refusals": []
}
```
