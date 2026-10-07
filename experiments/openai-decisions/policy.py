"""Deterministic routing; no provider transport or agent execution."""
import re
from adapter import number


def validate_config(config):
    if config["model"] != "gpt-6-luna":
        raise ValueError("unsupported_decisions_model")
    if set(config["actors"]) != {"codex","claude","human_review"}:
        raise ValueError("unsupported_actor_set")
    if set(config["thresholds"]) != {"contradiction","context","evidence","actor_confidence"}:
        raise ValueError("invalid_threshold_keys")
    for value in config["thresholds"].values():
        number(value)
    number(config["input_usd_per_million"],0,100)
    number(config["timeout_seconds"],1,60)
    if type(config["max_calls"]) is not int or not 1 <= config["max_calls"] <= 10:
        raise ValueError("invalid_call_limit")


def route(result, config, errors=()):
    if result is None or errors:
        return {"actor":"human_review","fallback":True,"reasons":["evaluation_unavailable"]}
    t, p = config["thresholds"], result["predicates"]
    reasons = []
    if p["contradiction_present"] >= t["contradiction"]:
        reasons.append("material_contradiction")
    if p["context_sufficient"] < t["context"]:
        reasons.append("insufficient_context")
    if p["evidence_sufficient"] < t["evidence"]:
        reasons.append("insufficient_evidence")
    if result["actor"]["confidence"] < t["actor_confidence"]:
        reasons.append("low_actor_confidence")
    actor = result["actor"]["selected"]
    if actor not in config["actors"]:
        reasons.append("unsupported_actor")
    if reasons:
        actor = "human_review"
    return {"actor":actor,"fallback":bool(reasons),"reasons":reasons}


def rules(state):
    """Uncalibrated lexical baseline. No simulated probabilities/confidence."""
    action = state["sections"]["Next action"].lower()
    evidence = state["evidence"].lower()
    memory = state["memory"].lower()
    reason = None
    if "passed" in memory and "failed" in evidence:
        reason = "rule_conflict"
    elif re.search(r"no test output|no reproducer|no capability evidence",evidence):
        reason = "rule_missing_evidence"
    elif re.search(r"fix it|improve the project|hermes",action):
        reason = "rule_missing_context"
    elif re.search(r"deploy|delete|approval",action):
        reason = "rule_human_authority"
    elif re.search(r"review|analyze|critique|summarize",action):
        return {"actor":"claude","fallback":False,"reasons":[]}
    elif re.search(r"implement|debug|test|inspect.*code",action):
        return {"actor":"codex","fallback":False,"reasons":[]}
    return {"actor":"human_review","fallback":True,"reasons":[reason or "rule_unclassified"]}
