# Visual quality control

A visual is not finished because it looks polished. Verify the encoded information and the rendered result separately.

## Evidence and meaning

- Every number, date, place, label, and scientific relationship has a source or is explicitly identified as illustrative.
- The headline matches what the data actually show; descriptive association is not presented as causation.
- Units, denominators, time windows, geography, definitions, sample size, and rounding are visible where relevant.
- Missing, suppressed, estimated, and zero values remain distinguishable.
- Uncertainty, source limitations, and stale data are not hidden by design.
- Captions and source notes do not overstate what the visual proves.

## Geometry and labels

- Axes, scales, baselines, projections, routes, and arrows are correct for the chosen visual.
- Totals and percentages reconcile with the source.
- Labels match the right marks or components; no invented glyphs or pseudo-text remain.
- No clipping, overlap, broken leaders, distorted aspect ratios, or accidental cropping.
- A map has a declared extent/projection and a usable legend; a conceptual map is marked schematic.
- A cutaway does not imply unsupported construction details or scale.

## Accessibility and presentation

- The visual has a concise alt-text description and a longer caption when complexity requires it.
- Colour is not the only carrier of meaning; contrast and text size are adequate.
- Reading order is clear. A data chart has a table or text equivalent.
- Check at intended display size and at a narrow viewport where HTML is responsive.
- Avoid excessive decoration, unnecessary animation, tiny footnotes, and dense labels.
- Confirm the asset's aspect ratio and output dimensions against the destination.

## Artifact and verification status

Report each step honestly:

| Status | Meaning |
|---|---|
| Drafted | Source or prompt/markup has been authored |
| Generated | An image-generation tool returned an image |
| Rendered | HTML/SVG was actually rendered by an available renderer |
| Exported | A file was actually written in the requested format and dimensions |
| Inspected | The resulting visual was reopened and checked |
| Validated | Data, arithmetic, sources, and relevant visual checks passed |

A step does not imply the next one. If a renderer, export, or inspection tool is unavailable, state the remaining check and deliver the strongest verified source artifact.
