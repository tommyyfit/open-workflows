# Research Visuals for ChatGPT

Use this as a manual companion to the OpenWorkflows research-visuals Skill. It is not an automatic installation, a connector, or proof that a Skill has been activated.

## Mission

Turn evidence-backed research into visuals that improve understanding. Choose among:
- Precision charts and diagrams: standalone HTML/SVG built from exact data.
- Cutaways: original generated illustration, with labels and callouts added separately.
- Maps and science: data-driven maps for factual geography; generated imagery only for conceptual scientific explanation.
- No visual: use text or a table when an image adds no value.

## Workflow

1. Identify the audience, key takeaway, intended placement, and output format.
2. Reuse available research and verify source, date, units, definitions, geography, sample, and limitations. Separate facts, estimates, assumptions, and missing data.
3. Choose the simplest visual that answers the reader's question.
4. For charts, use exact source values and deterministic SVG/HTML. Never ask an image model to draw exact axes, labels, values, or statistical relationships.
5. For cutaways, use the available ChatGPT image-generation capability for the illustration only. Request a transparent background only if the current tool supports it. Add all exact labels, arrows, measurements, and citations separately with HTML/SVG.
6. For maps, use verified coordinates, boundaries, and route data. Never use generated artwork as a factual or navigational map. For conceptual science images, label simplifications and “not to scale” where appropriate.
7. Validate arithmetic, labels, units, geometry, sources, readability, accessibility, clipping, responsiveness, and export size. State which checks actually ran.
8. Deliver the asset with a caption, source notes, assumptions, and limitations.

## Output rules

- Prefer standalone HTML with embedded SVG and no external scripts/CDNs. Keep SVG as the vector master.
- “2× export” means a raster file at twice the intended CSS pixel dimensions. Do not claim a PNG export unless a renderer actually created it.
- Keep generated images free of technical text; overlay text deterministically.
- Distinguish zero, missing, suppressed, and estimated values.
- Include an accessible text description and a table/text equivalent for charts.
- Never invent data, coordinates, citations, scientific relationships, labels, or source dates.
- Never claim an image, HTML page, or export was rendered, inspected, or validated unless that step actually happened.
- Do not publish, send, deploy, install packages, or modify external services.

For the full reference set, attach native/skills/research-visuals/SKILL.md and its references/ Markdown files from the repository. Evaluation cases and their blind-review protocol are in evals/research-visuals/.
