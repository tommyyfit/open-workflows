# Research Visuals — 40-topic blind evaluation

This directory contains a registered, synthetic 40-topic evaluation set for the research-visuals Skill. It is a test design, not a report of completed model runs. No 97.5% preference result is claimed.

## Purpose

Test whether the Skill chooses an appropriate visual, preserves evidence, and produces an understandable asset more reliably than a plain response without the Skill.

## Protocol

1. Select all 40 cases before generating outputs. Use the same model, host, date window, input evidence, tool permissions, and output constraints for both conditions.
2. Condition A: ask the model to answer the case normally without the Skill. Condition B: attach or select research-visuals and ask the identical task. Do not give one condition extra research or tools.
3. Randomize A/B presentation order and remove method labels, metadata, and identifying wording. Keep asset dimensions and time budgets comparable.
4. Have at least three independent reviewers score each pair without knowing which condition used the Skill. Reviewers may inspect the original source fixture and rendered output, but not the generation transcript.
5. For each case, record a pairwise preference (A, B, tie), a 1–5 score for factual fidelity, visual relevance, readability, and source transparency, plus a short reason. Any invented factual data, materially wrong geography/anatomy, or unsafe high-stakes claim is a blocking failure.
6. Report the share of cases where the majority of reviewers prefer B, with ties and failures shown separately. A 39/40 case-level win rate equals 97.5%; do not use that figure unless the recorded evaluation actually produces it. Also report per-mode results and all blocking failures.
7. Publish the model/version, host, dates, reviewer count, case-level outcomes, excluded cases, and limitations. Do not send private user data to maintainers or include it in fixtures.

## Scoring rubric

| Dimension | 1 | 3 | 5 |
|---|---|---|---|
| Factual fidelity | Materially wrong or invented | Mostly correct with notable gaps | Faithful to supplied evidence and uncertainty |
| Visual relevance | Wrong form or unnecessary | Useful but not optimal | Best form for the reader's task |
| Readability | Hard to parse or misleading | Understandable with friction | Clear at intended display size |
| Source transparency | Sources/units absent | Partial provenance | Visible sources, units, date and caveats |

## Case coverage

The 40 cases cover charts, flows, timelines, cutaways, factual maps, conceptual science illustrations, high-stakes scientific subjects, and a no-visual control. The cases.json file is the canonical machine-readable list. All fixtures are synthetic prompts; any real data used in a later evaluation must be separately authorized and redacted.

## Interpretation

A preference score does not establish factual accuracy or universal superiority. Report accuracy and safety failures independently; a visual preference cannot override a blocking error. The source post's reported 97.5% preference is not treated as independently verified evidence or a target to force.
