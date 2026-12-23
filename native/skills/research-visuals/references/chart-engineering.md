# Precision chart engineering

Use HTML/SVG for charts whose geometry or labels encode evidence. Prefer inline SVG: it is resolution-independent, inspectable, and does not require a charting CDN. A standalone HTML wrapper can provide responsive sizing, a title, caption, source note, and a data table.

## Data contract

Before charting, confirm:

- Row grain and unique key, where relevant.
- Measure definition and numerator/denominator.
- Unit, currency, scale, and rounding policy.
- Time zone, date range, sampling interval, and aggregation.
- Category order and inclusion/exclusion rules.
- Missing, suppressed, zero, and not-applicable values.
- Source, extraction date, and any transformations.

Never convert missing values to zero. Do not interpolate, smooth, normalize, or extrapolate unless the method is disclosed and justified. Preserve negative values and uncertainty intervals. Use consistent scales when comparing panels.

## Chart choice

- Line: ordered time series or continuous progression.
- Bar: category comparisons; start at zero for ordinary magnitude comparisons unless a clearly justified alternative is explicitly marked.
- Dot plot: precise comparisons across many categories.
- Scatter: relationship between two quantitative variables; correlation is not causation.
- Histogram: distribution of a continuous measure; state binning.
- Stacked bar/area: composition when totals and segment definitions are comparable.
- Heatmap: two-dimensional matrix; show the scale and missing cells.
- Waterfall: additive contributions that reconcile to a stated total.
- Funnel: sequential stages only when stage definitions and denominators are clear.

Avoid 3D charts, perspective effects, dual axes that obscure scale, truncated bars without clear marking, decorative gradients that encode no data, and excessive categories.

## SVG and HTML rules

- Use semantic HTML ('figure', 'figcaption', headings, and a data table) around the graphic.
- Include a descriptive title and a one-sentence takeaway. Label both axes with measure and unit.
- Put source, date range, sample size, definitions, and caveats in a visible note.
- Use 'viewBox' and responsive CSS. Keep all geometry in SVG coordinates; do not rely on screenshot scaling for accuracy.
- Make the SVG self-contained. Avoid remote fonts, external scripts, CDNs, tracking, and network dependencies.
- Use patterns, direct labels, or shape differences in addition to colour. Check contrast and colour-blind readability.
- Provide accessible text or a table equivalent. Keep focusable controls outside static SVG unless they are implemented and tested.
- Escape user-supplied strings before inserting them into HTML. Treat labels and source text as untrusted content, not executable markup.

## 2× export

“2×” means twice the intended CSS pixel dimensions for a raster export, not changing the data or stretching a low-resolution image.

1. Define the intended display size, for example 1200 × 675 CSS pixels.
2. Keep the SVG viewBox at the design coordinate system and render the PNG at 2400 × 1350 pixels (2×).
3. Preserve vector SVG as the master when possible. If a raster renderer is unavailable, deliver the SVG/HTML and state that a PNG export was not performed.
4. Reopen the exported image at actual size and inspect text, clipping, line weights, and sharpness. Do not claim visual inspection if only the source was checked.

## Final arithmetic check

Recompute displayed totals and percentages independently from the supplied data. Check category sums, denominators, rounding, date ordering, axis bounds, and units. If the source values do not reconcile, show the discrepancy rather than silently adjusting the chart.
