"""Deterministic, local-only domain computations for supplied fictional or verified inputs."""

from collections import Counter, defaultdict
from datetime import date
import math
import re


def finite(value):
    if type(value) not in (int, float) or abs(value) > 1e15 or not math.isfinite(value):
        raise ValueError("expected finite numeric input within supported range")
    return value


def number(row, field):
    return finite(row.get(field))


def iso(value):
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        raise ValueError("expected ISO date YYYY-MM-DD")
    return date.fromisoformat(value)


def reconcile(payload):
    policy = payload["policy"]
    tolerance = policy.get("dateToleranceDays", 0)
    if type(tolerance) is not int or not 0 <= tolerance <= 31:
        raise ValueError("invalid date tolerance")
    period = payload["period"]
    start, end = iso(period.get("start")), iso(period.get("end"))
    if start > end:
        raise ValueError("reversed reconciliation period")
    excluded = {}

    def prepare(key):
        ids, valid, outside = set(), [], []
        rows = payload[key]
        if type(rows) is not list or len(rows) > 1000:
            raise ValueError("limit is 1000 rows per input source")
        for row in rows:
            if type(row) is not dict:
                raise ValueError("ledger/bank entries must be objects")
            identifier, currency, amount = (row.get(k) for k in ("id", "currency", "amountMinor"))
            if not isinstance(identifier, str) or not identifier.strip() or identifier in ids:
                raise ValueError("row IDs must be nonempty and unique per source")
            ids.add(identifier)
            if not isinstance(currency, str) or not re.fullmatch("[A-Z]{3}", currency):
                raise ValueError("currency must be a three-letter uppercase code")
            if type(amount) is not int or abs(amount) > 10**12:
                raise ValueError("amountMinor must be a bounded signed integer")
            day = iso(row.get("date"))
            ref = row.get("reference", "")
            if not isinstance(ref, str):
                raise ValueError("reference must be text if present")
            if start <= day <= end:
                valid.append((identifier, currency, amount, day, ref.strip()))
            else:
                outside.append(identifier)
        excluded[key] = outside
        return valid

    ledger, bank = prepare("ledger"), prepare("bank")
    matches, used_l, used_b = [], set(), set()
    ref_l, ref_b = Counter(row[4] for row in ledger), Counter(row[4] for row in bank)

    bank_by_amount = defaultdict(list)
    for row in bank:
        bank_by_amount[row[1:3]].append(row)

    def candidates(ref_pass):
        forward, reverse = defaultdict(list), defaultdict(list)
        for lid, lc, la, ld, lr in ledger:
            if lid in used_l or (not ref_pass and lr and lr in ref_b):
                continue
            for bid, _, _, bd, br in bank_by_amount[(lc, la)]:
                if bid in used_b or (not ref_pass and br and br in ref_l) or abs((ld-bd).days) > tolerance:
                    continue
                if ref_pass and not (lr and lr == br and ref_l[lr] == ref_b[br] == 1):
                    continue
                if not ref_pass and lr and br:
                    # No fallback around two explicit references (including duplicated references).
                    continue
                forward[lid].append(bid)
                reverse[bid].append(lid)
        return forward, reverse

    for ref_pass in (True, False):
        forward, reverse = candidates(ref_pass)
        for lid, options in forward.items():
            if len(options) == 1 and len(reverse[options[0]]) == 1:
                bid = options[0]
                used_l.add(lid)
                used_b.add(bid)
                matches.append({"ledger": lid, "bank": bid, "rule": "unique_reference" if ref_pass else "unique_amount_date"})
    # Report still-plausible candidates, including duplicated references suppressed above.
    ambiguous = {}
    for lid, lc, la, ld, lr in ledger:
        if lid not in used_l:
            options = [bid for bid, _, _, bd, br in bank_by_amount[(lc, la)] if bid not in used_b
                       and abs((ld-bd).days) <= tolerance
                       and (not lr or not br or lr == br)]
            if options:
                ambiguous[lid] = options
    totals = defaultdict(lambda: {"ledger_minor": 0, "bank_minor": 0})
    for source, rows in (("ledger", ledger), ("bank", bank)):
        for _, currency, amount, _, _ in rows:
            totals[currency][source + "_minor"] += amount
    for row in totals.values():
        row["bank_minus_ledger_minor"] = row["bank_minor"] - row["ledger_minor"]
    return {
        "matches": matches, "ambiguous_candidates": ambiguous,
        "unmatched_ledger": [row[0] for row in ledger if row[0] not in used_l],
        "unmatched_bank": [row[0] for row in bank if row[0] not in used_b],
        "outside_period": excluded, "movement_by_currency": dict(totals),
        "limitations": ["Movement, not balance verification.", "No currency conversion, splits or postings."],
        "approval_required": True,
    }


def dcf(payload):
    model, forecasts, scenarios = (payload[field] for field in ("model", "forecasts", "scenarios"))
    if type(model) is not dict or type(forecasts) is not list or type(scenarios) is not list:
        raise ValueError("model must be an object; forecasts and scenarios must be lists")
    if (type(model.get("currency")) is not str or not re.fullmatch("[A-Z]{3}", model["currency"])
            or type(model.get("unit")) is not str or not model["unit"].strip()):
        raise ValueError("supply currency and unit")
    valued = iso(model.get("valuationDate"))
    if (valued.month, valued.day) != (12, 31) or not 1 <= len(forecasts) <= 30 or len(scenarios) > 100:
        raise ValueError("annual year-end model requires 1–30 forecasts and at most 100 scenarios")
    bridge = {key: number(model, key) for key in ("cash", "debt", "otherClaims") if model.get(key) is not None}
    if any(value < 0 for value in bridge.values()):
        raise ValueError("bridge balances must be nonnegative")
    flows = []
    tax_overrides = []
    for i, row in enumerate(forecasts, 1):
        if type(row) is not dict or type(row.get("year")) is not int or row["year"] != valued.year + i:
            raise ValueError("forecast years must be contiguous after valuation date")
        ebit = number(row, "ebit")
        if "cashTaxes" in row:
            if "taxRate" in row:
                tax_overrides.append(row["year"])
            tax = number(row, "cashTaxes")
            if tax < 0:
                raise ValueError("negative cash taxes are not supported")
        else:
            rate = number(row, "taxRate")
            if not 0 <= rate <= 1 or ebit < 0:
                raise ValueError("loss years require explicit cashTaxes")
            tax = ebit * rate
        da, capex = number(row, "da"), number(row, "capex")
        if min(da, capex) < 0:
            raise ValueError("D&A and capex must be nonnegative")
        flows.append(ebit - tax + da - capex - number(row, "nwcChange"))

    def valuation(wacc, growth):
        if not -1 < growth < wacc:
            raise ValueError("require WACC > growth > −100%")
        try:
            factors = [(1 + wacc)**i for i in range(1, len(flows) + 1)]
        except OverflowError as error:
            raise ValueError("discount factors outside supported numeric range") from error
        if any(factor == 0 or not math.isfinite(factor) for factor in factors):
            raise ValueError("discount factors outside supported numeric range")
        present = [v / factor for v, factor in zip(flows, factors)]
        terminal = None
        if flows[-1] > 0 and model.get("terminalNormalized") is True:
            terminal = flows[-1] * (1 + growth) / (wacc - growth)
        ev = None if terminal is None else sum(present) + terminal / factors[-1]
        equity = None
        if ev is not None and len(bridge) == 3:
            equity = ev + bridge["cash"] - bridge["debt"] - bridge["otherClaims"]
        for result in [*present, terminal, ev, equity]:
            if result is not None and not math.isfinite(result):
                raise ValueError("valuation overflow")
        return {"forecast_pv": present, "terminal_value_year_n": terminal, "enterprise_value": ev, "equity_value": equity}

    result = valuation(number(model, "wacc"), number(model, "growth"))
    sensitivity = []
    for row in scenarios:
        if type(row) is not dict:
            raise ValueError("scenarios must be objects")
        try:
            wacc, growth = number(row, "wacc"), number(row, "growth")
            sensitivity.append({"wacc": wacc, "growth": growth, **valuation(wacc, growth)})
        except (ValueError, OverflowError, ZeroDivisionError) as error:
            sensitivity.append({"wacc": row.get("wacc"), "growth": row.get("growth"), "invalid": str(error)})
    return {"currency": model["currency"], "unit": model["unit"], "fcff": flows,
            **result, "sensitivity": sensitivity, "approval_required": True,
            "limitations": ["Illustrative end-of-year model; not advice.", "Unknown terminal or equity value is null."]
            + (["Explicit cash taxes override supplied tax rates in years: " + ", ".join(map(str, tax_overrides))] if tax_overrides else [])}


def analyze(workflow, payload):
    if workflow == "finance":
        return reconcile(payload)
    if workflow == "banking":
        return dcf(payload)
    raise ValueError("this workflow provides a guided prompt, not deterministic analysis")
