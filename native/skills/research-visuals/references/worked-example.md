# Fictional worked example

## Fictional input

A report needs to explain monthly sign-ups for a fictional service. The supplied table contains:

| Month | Sign-ups |
|---|---:|
| January | 120 |
| February | 135 |
| March | 0 |
| April | 162 |
| May | Missing |
| June | 190 |

The user asks for a clean visual for a presentation.

## Correct visual decision

Use a line chart for the monthly trend, with a visible gap at May. Keep March's observed zero at zero; do not treat May's missing value as zero or interpolate it. Add a short note: “May data not supplied.” Do not imply that sign-ups increased continuously.

## Asset specification

- Title: “Monthly sign-ups”
- Subtitle: “Fictional sample data, January–June”
- X-axis: month
- Y-axis: sign-ups (accounts)
- Source note: “User-supplied fictional fixture; no external source”
- Design: simple 16:9 vector chart, direct value labels where they remain legible
- Missingness: gap at May, with an explicit annotation
- Export: SVG master; optional PNG at twice the intended display dimensions if a renderer is available

## Quality checks

- Confirm the six supplied states are represented in order.
- Confirm March is zero and May is missing.
- Recheck that no line bridges the missing month.
- Confirm axis unit and source note are visible.
- Inspect the rendered file before claiming a PNG export was checked.

## Honest delivery note

“The SVG chart preserves the supplied zero and the missing May value as separate states. The source values are fictional. PNG export and rendered-image inspection remain unverified unless those steps were actually performed.”
