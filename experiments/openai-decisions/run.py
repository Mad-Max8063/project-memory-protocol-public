"""Bounded benchmark and PMP replay. Standard library only; default is local."""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
from pathlib import Path
import statistics
import subprocess
import time
import uuid

from adapter import (ROOT, digest, snapshot, questions, request_body, send,
                     normalize, usage, parse_sections, validate)
from policy import validate_config, route, rules

HERE = Path(__file__).resolve().parent


def write_json(path, value):
    path.write_text(json.dumps(value,indent=2,ensure_ascii=False,allow_nan=False)+"\n",encoding="utf-8")


def render(text, replacements):
    sections = parse_sections(text)
    if set(replacements) - {s.name for s in sections}:
        raise ValueError("unknown_section")
    preamble = text.split("## Identity",1)[0]
    return preamble + "\n\n".join("## " + s.name + "\n\n" + replacements.get(s.name,s.body) for s in sections) + "\n"


def evaluate(state, mode, config, allowed=True):
    started = time.perf_counter()
    raw, result, errors, attempted = None, None, [], False
    if mode == "live":
        if not allowed:
            errors = ["call_limit"]
        elif not os.environ.get("OPENAI_API_KEY"):
            errors = ["missing_api_key"]
        else:
            attempted = True
            try:
                raw = send(request_body(state,config),config["timeout_seconds"])
                result = normalize(raw,config)
            except RuntimeError as exc:
                errors = [str(exc)]
            except (ValueError,KeyError,TypeError):
                errors = ["invalid_or_refused_response"]
    routing = rules(state) if mode == "rules" else route(result,config,errors)
    tokens = usage(raw)
    estimated = tokens["input_tokens"] * config["input_usd_per_million"] / 1_000_000 if tokens else (0.0 if not attempted else None)
    elapsed = round((time.perf_counter()-started)*1000,3)
    return {"schema":"pmp-decision-router/experimental-1", "timestamp":dt.datetime.now(dt.timezone.utc).isoformat(),
            "adapter":"pmp-decision-router", "provider":"openai" if mode == "live" else "local-rules",
            "model":raw.get("model",config["model"]) if isinstance(raw,dict) else (config["model"] if mode == "live" else None),
            "mode":mode,"state_reference":{"path":"INPUT.md","sha256":state["state_sha256"]},
            "handoff_sha256":state["handoff_sha256"],"evidence_sha256":state["evidence_sha256"],
            "questions":questions(config) if mode == "live" else [],
            "normalized_result":result,"thresholds":config["thresholds"],"routing":routing,
            "fallback_reason":routing["reasons"],"latency_ms":elapsed,"provider_latency_ms":elapsed if attempted else None,
            "usage":tokens,"estimated_cost_usd":estimated,"actual_cost_usd":None,
            "errors":errors,"refusals":[a.get("name") for a in raw.get("answers",[]) if isinstance(a,dict) and a.get("type") == "refusal"] if isinstance(raw,dict) and isinstance(raw.get("answers"),list) else [],
            "call_attempted":attempted, "provider_evaluated":result is not None,
            "config":config}


def output_memory(state, record):
    actor = record["routing"]["actor"]
    task = state["sections"]["Next action"]
    next_action = ("Human reviewer: resolve evaluation errors or fallback reasons in decision.json, then review the original next action in INPUT.md."
                   if record["routing"]["fallback"] else f"{actor}: read decision.json and INPUT.md, then perform this original bounded action: {task}")
    return render(state["memory"], {
        "Current state":"[VERIFIED] The local router recorded a " + record["mode"] + " evaluation and an advisory route in decision.json. Provider evaluation completed: " + str(record["provider_evaluated"]) + ". No next actor execution was observed.",
        "Active decisions":state["sections"]["Active decisions"] + "\n\n[DOCUMENTED] Advisory route: " + actor + "; subject to existing authority and constraints. Evidence: decision.json.",
        "Next action":next_action,
        "Evidence":state["sections"]["Evidence"]+"\n\n- [decision record](decision.json)\n- [exact input](INPUT.md)\n- [previous handoff](INPUT_HANDOFF.md)\n- [attached evidence](INPUT_EVIDENCE.txt)"})
def persist(directory, state, record):
    directory.mkdir(parents=True,exist_ok=False)
    (directory/"INPUT.md").write_bytes(state["memory"].encode("utf-8"))
    (directory/"INPUT_HANDOFF.md").write_bytes(state["previous_handoff"].encode("utf-8"))
    (directory/"INPUT_EVIDENCE.txt").write_bytes(state["evidence"].encode("utf-8"))
    write_json(directory/"decision.json",record)
    memory = output_memory(state,record)
    next_action = {s.name:s.body for s in parse_sections(memory)}["Next action"]
    actor = record["routing"]["actor"]
    (directory/"PROJECT_MEMORY.md").write_bytes(memory.encode("utf-8"))
    (directory/"HANDOFF.md").write_text("# Decision handoff\n\nActor: PMP Decision Router\n\nResult: advisory route to " + actor + ".\n\nEvidence: decision.json; input hashes recorded there.\n\nErrors: " + ", ".join(record["errors"]) + "\n\nNext action: " + next_action + "\n\nAuthority: preserve INPUT.md constraints. No hidden model identity, independent session, or downstream execution is proven.\n",encoding="utf-8")
    if validate(directory/"PROJECT_MEMORY.md"):
        raise ValueError("invalid_generated_memory")


def summary(rows, mode):
    evaluated = [r for r in rows if not r["errors"]]
    results = [r["normalized_result"] for r in evaluated if r["normalized_result"]]
    attempted = [r for r in rows if r["call_attempted"]]
    known_tokens = [r["usage"]["total_tokens"] for r in attempted if r["usage"]]
    return {"cases":len(rows),"evaluated_cases":len(evaluated),"provider_evaluated_cases":len(results),
        "routing_accuracy":sum(r["match"] is True for r in evaluated)/len(evaluated) if evaluated else None,
        "routing_accuracy_denominator":len(evaluated),"error_rate":sum(bool(r["errors"]) for r in rows)/len(rows),
        "fallback_rate":sum(r["routing"]["fallback"] for r in rows)/len(rows),
        "average_confidence":statistics.mean(r["actor"]["confidence"] for r in results) if results else None,
        "average_latency_ms":statistics.mean(r["latency_ms"] for r in rows),
        "average_provider_latency_ms":statistics.mean(r["provider_latency_ms"] for r in attempted) if attempted else None,
        "calls_attempted":len(attempted),"total_tokens":sum(known_tokens) if len(known_tokens) == len(attempted) else None,
        "estimated_total_cost_usd":sum(r["estimated_cost_usd"] for r in rows) if all(r["estimated_cost_usd"] is not None for r in rows) else None,
        "actual_total_cost_usd":None,
        "metric_scope":"authored-fixture baseline" if mode == "rules" else "successfully normalized live evaluations only; all errors remain in rows and error_rate",
        "predicate_errors":{key:{"false_positive":sum(r["predicate_matches"][key] is False and r["normalized_result"]["predicates"][key] >= (r["thresholds"]["contradiction"] if key == "contradiction_present" else r["thresholds"]["context" if key == "context_sufficient" else "evidence"]) for r in evaluated if r["normalized_result"]),
                               "false_negative":sum(r["predicate_matches"][key] is False and r["normalized_result"]["predicates"][key] < (r["thresholds"]["contradiction"] if key == "contradiction_present" else r["thresholds"]["context" if key == "context_sufficient" else "evidence"]) for r in evaluated if r["normalized_result"]),
                               "mismatches":sum(r["predicate_matches"].get(key) is False for r in evaluated)} for key in ("context_sufficient","evidence_sufficient","contradiction_present")} if results else None}


def report_markdown(report):
    lines = ["# PMP Decision Router benchmark", "", "Mode: " + report["mode"], "", "Labels are author-defined before execution; not independently established ground truth.", "", "```json",json.dumps(report["metrics"],indent=2),"```", "", "| Case | Expected | Selected | Match | Confidence | Fallback | Errors |", "|---|---|---|---|---|---|---|"]
    for r in report["cases"]:
        confidence = r["normalized_result"]["actor"]["confidence"] if r["normalized_result"] else None
        lines.append(f"| {r['id']} | {r['expected']['actor']} | {r['routing']['actor']} | {r['match']} | {confidence} | {r['routing']['fallback']} | {','.join(r['errors'])} |")
    for r in report["cases"]:
        lines.extend(["", "## " + r["id"], "", "```json", json.dumps({k:r[k] for k in (
            "expected","normalized_result","routing","predicate_matches","quality_match",
            "latency_ms","provider_latency_ms","usage","estimated_cost_usd","errors","refusals")},indent=2), "```"])
    return "\n".join(lines)+"\n"


def recover(directory):
    errors = validate(directory/"PROJECT_MEMORY.md")
    if errors:
        raise ValueError("invalid_recovery_memory")
    state = snapshot(directory/"INPUT.md",(directory/"INPUT_HANDOFF.md").read_bytes().decode("utf-8"),(directory/"INPUT_EVIDENCE.txt").read_bytes().decode("utf-8"))
    record = json.loads((directory/"decision.json").read_text(encoding="utf-8"))
    if record["state_reference"]["sha256"] != state["state_sha256"] or record["handoff_sha256"] != state["handoff_sha256"] or record["evidence_sha256"] != state["evidence_sha256"]:
        raise ValueError("recovery_input_hash_mismatch")
    validate_config(record["config"])
    expected_route = rules(state) if record["mode"] == "rules" else route(record["normalized_result"],record["config"],record["errors"])
    if expected_route != record["routing"]:
        raise ValueError("recovery_route_mismatch")
    if (directory/"PROJECT_MEMORY.md").read_bytes() != output_memory(state,record).encode("utf-8"):
        raise ValueError("recovery_output_mismatch")
    current = {s.name:s.body for s in parse_sections((directory/"PROJECT_MEMORY.md").read_text(encoding="utf-8"))}
    return {"actor":record["routing"]["actor"],"next_action":current["Next action"],"evidence":"decision.json","input_integrity":"verified","provider_evaluated":record["provider_evaluated"]}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode",choices=("rules","live"),default="rules")
    parser.add_argument("--config",type=Path,default=HERE/"config.json")
    parser.add_argument("--out",type=Path,default=HERE/"runs")
    parser.add_argument("--memory",type=Path)
    parser.add_argument("--handoff",type=Path)
    parser.add_argument("--evidence",type=Path)
    parser.add_argument("--recover",type=Path)
    args = parser.parse_args(argv)
    if args.recover:
        print(json.dumps(recover(args.recover),indent=2))
        return 0
    config = json.loads(args.config.read_text(encoding="utf-8"))
    validate_config(config)
    folder = args.out.resolve()/ (dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%S") + "-" + args.mode + "-" + uuid.uuid4().hex[:8])
    folder.mkdir(parents=True,exist_ok=False)
    fixtures_path = HERE/"fixtures"/"cases.json"
    fixtures = json.loads(fixtures_path.read_text(encoding="utf-8")) if not args.memory else [{"id":"repository-replay","expected":None}]
    rows, calls = [], 0
    for case in fixtures:
        if args.memory:
            state = snapshot(args.memory.resolve(),args.handoff.read_text(encoding="utf-8") if args.handoff else "",args.evidence.read_text(encoding="utf-8") if args.evidence else "")
        else:
            memory = render((HERE/"fixtures"/"baseline.md").read_text(encoding="utf-8"),case["sections"])
            input_path = folder/(case["id"]+"-input.md")
            input_path.write_text(memory,encoding="utf-8")
            state = snapshot(input_path,case["handoff"],case["evidence"])
        record = evaluate(state,args.mode,config,calls < config["max_calls"])
        calls += int(record["call_attempted"])
        record.update(id=case["id"],expected=case["expected"],match=None,predicate_matches={},quality_match=None)
        if case["expected"] and not record["errors"]:
            record["match"] = record["routing"]["actor"] == case["expected"]["actor"]
            if record["normalized_result"]:
                for name, label, threshold in (("context_sufficient","context","context"),("evidence_sufficient","evidence","evidence"),("contradiction_present","contradiction","contradiction")):
                    record["predicate_matches"][name] = (record["normalized_result"]["predicates"][name] >= config["thresholds"][threshold]) == case["expected"][label]
                record["quality_match"] = record["normalized_result"]["quality"]["level"] == case["expected"]["quality"]
        persist(folder/case["id"],state,record)
        rows.append(record)
    try:
        revision = subprocess.check_output(["git","-C",str(ROOT),"rev-parse","HEAD"],text=True,stderr=subprocess.DEVNULL).strip()
    except (OSError,subprocess.CalledProcessError):
        revision = None
    metrics = summary(rows,args.mode) if not args.memory else None
    report = {"mode":args.mode,"revision":revision,"fixtures_sha256":digest(fixtures_path.read_bytes()) if not args.memory else None,
              "config_sha256":digest(args.config.read_bytes()),"metrics":metrics,"cases":rows}
    write_json(folder/"report.json",report)
    if not args.memory:
        (folder/"report.md").write_text(report_markdown(report),encoding="utf-8")
    print(json.dumps({"output":str(folder),"metrics":metrics,"routing":rows[0]["routing"] if args.memory else None},indent=2))
    return 1 if any(r["errors"] for r in rows) else 0


if __name__ == "__main__":
    raise SystemExit(main())
