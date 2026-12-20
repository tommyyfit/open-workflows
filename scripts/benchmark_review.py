"""Reproducible checks against a known synthetic reconciliation fixture, not an AI benchmark."""
from pathlib import Path
import json
import statistics
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from openworkflows.analysis import reconcile


def fixture():
    # A mixed batch with unique pairs, duplicate references and differing currency.
    date = "2026-03-01"
    ledger, bank = [], []
    for i in range(120):
        common = dict(date=date, currency="CZK", amountMinor=1000+i, reference=f"REF-{i}")
        ledger.append(dict(id=f"L{i}", **common))
        bank.append(dict(id=f"B{i}", **common))
    for i in range(120, 140):
        shared = dict(date=date, currency="CZK", amountMinor=1000+i, reference=f"REF-{i}")
        ledger.append(dict(id=f"L{i}", **shared))
        bank += [dict(id=f"B{i}A", **shared), dict(id=f"B{i}B", **shared)]
    for i in range(140, 160):
        ledger.append(dict(id=f"L{i}", date=date, currency="CZK", amountMinor=1000+i, reference=f"REF-{i}"))
        bank.append(dict(id=f"B{i}", date=date, currency="EUR", amountMinor=1000+i, reference=f"REF-{i}"))
    return {"period":{"start":date,"end":date}, "policy":{"dateToleranceDays":0},
            "ledger":ledger, "bank":bank}, {(f"L{i}",f"B{i}") for i in range(120)}


def first_match_amount_only(inputs):
    output = set()
    for left in inputs["ledger"]:
        right = next((r for r in inputs["bank"] if r["amountMinor"] == left["amountMinor"]), None)
        if right:
            output.add((left["id"], right["id"]))
    return output


def metrics(found, expected):
    return {"true_pairs": len(found & expected), "false_pairs": len(found - expected),
            "missed_pairs": len(expected - found)}


def main():
    data, expected = fixture()
    timings, result = [], None
    for _ in range(25):
        start = time.perf_counter_ns()
        result = reconcile(data)
        timings.append((time.perf_counter_ns() - start) / 1e6)
    pairs = {(r["ledger"],r["bank"]) for r in result["matches"]}
    print(json.dumps({
        "fixture": "FICTIONAL TEST DATA — NOT LIVE FINANCIAL INFORMATION",
        "scope": "Known fixture; comparative model quality or real adoption not measured",
        "ledger_rows": len(data["ledger"]), "bank_rows": len(data["bank"]),
        "first_match_amount_only_control": metrics(first_match_amount_only(data),expected),
        "openworkflows": metrics(pairs,expected),
        "ambiguities_to_review": len(result["ambiguous_candidates"]),
        "median_local_elapsed_ms": round(statistics.median(timings),3),
        "iterations":len(timings),
    }, indent=2))
    if pairs != expected or len(result["ambiguous_candidates"]) != 20:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
