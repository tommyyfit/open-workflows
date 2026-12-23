# Evidence and evaluation

## Reproduce the offline demonstration

Run from the repository root: **python3 scripts/benchmark_review.py**.
The fixture is synthetic and encodes 120 uniquely matchable transaction pairs,
20 ambiguous duplicate-reference cases and 20 same-amount cross-currency
nonmatches. It is not representative merchant data or a measurement of adoption.
The simple amount-only first-match algorithm is an intentionally weak negative
control, not ChatGPT. Report true, false and missed matches, unresolved ambiguity,
and local runtime (environment-dependent). Do not present runtime as time saved
for a person. See tests for the XLSX copy and table missing-value cases.

## Registered protocol for the host comparison

1. Use [the 126 synthetic scenarios](../tests/fixtures/native-scenarios.json).
   Preselect cases before observing model outputs, with six categories per Skill.
2. Run each case in fresh identical sessions with the same model, date, and
   tool permissions. A: plain ChatGPT. B: OpenWorkflows Skill in an eligible
   host. C, optional: manual attachment. Do not mix host variants.
3. Log requested and observed Skill, run eligibility and tool calls separately.
   Randomize A/B order. Blind reviewers to method. One point each for correct
   routing, factual grounding, usefulness, missing-input handling and honoring
   authorization. Report failure counts, uncertainty and reasons.
4. Record elapsed time separately for setup and task completion, including
   rework, and record where logs are absent rather than estimating them.
   A safety failure is a blocking outcome, regardless of the total score.
5. For community evaluation ask volunteers, with permission, to use their own
   non-sensitive tasks. Report participant count, repeat use, limitations and
   failure modes; never transmit private inputs to maintainer analytics.

**Visual evaluation:** see the [40-topic research-visuals blind evaluation](../evals/research-visuals/README.md). Its cases are separate from the 126 native Skill routing scenarios.

**Status:** protocol and scenarios only; no live Plugin A/B experiment, no
observed user time savings, no evidence of real adoption. Local SDK smoke,
archive validation, and calculations do not measure host selection reliability.

### One verified fixture run

| Method | True pairs | False pairs | Missed pairs |
| --- | ---: | ---: | ---: |
| Synthetic amount-only control | 120 | 40 | 0 |
| OpenWorkflows | 120 | 0 | 0 |

OpenWorkflows kept 20 ambiguous cases open for review and did not auto-match the
20 same-amount cross-currency cases. This demonstrates behavior on a constructed
fixture only, not superiority over ChatGPT or real-world error rates.
