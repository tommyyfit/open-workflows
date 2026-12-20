"""Descriptive coverage and observed ranges, with no implicit time grain."""
from collections import Counter
from html import escape
from statistics import median


def summary(columns, rows):
    n = len(rows)
    count_missing = sum(v is None for row in rows for v in row)
    duplicate_count = sum(count - 1 for count in Counter(tuple((type(v).__name__, v) for v in row) for row in rows).values())
    coverage = n * len(columns) - count_missing
    cards = (("Rows supplied", n), ("Cells observed", f"{coverage:,} / {n * len(columns):,}"),
             ("Missing cells", count_missing), ("Exact duplicate rows", duplicate_count))
    cards_html = "".join(f'<div class="card"><dt>{label}</dt><dd>{value}</dd></div>' for label, value in cards)
    stats = []
    chart = []
    for i, label in enumerate(columns):
        values = [row[i] for row in rows if row[i] is not None]
        numeric = bool(values) and all(type(v) in (float, int) for v in values)
        fill = round(len(values) / n * 100) if n else 0
        if n:
            chart.append(f'<li><span>{escape(label)}</span><svg aria-hidden="true" viewBox="0 0 100 8" preserveAspectRatio="none"><rect width="100" height="8" fill="#dbe4ec"/><rect width="{fill}" height="8" fill="#1e5a89"/></svg><span>{len(values)} / {n}</span></li>')
        note = "No numeric summary" if not numeric else f"{min(values):,.6g} / {median(values):,.6g} / {max(values):,.6g}"
        stats.append(f'<tr><th scope="row">{escape(label)}</th><td>{len(values)} / {n}</td><td>{note}</td></tr>')
    alerts = (" Exact duplicates are reported, not removed." if duplicate_count else "") + (" No zero imputation." if count_missing else "")
    return f'''<section aria-labelledby="coverage-title"><h2 id="coverage-title">Data quality and coverage</h2>
<dl class="cards">{cards_html}</dl><p class="note">Observed means not null. Numeric ranges use observed numeric values only.{alerts} No time trend or causal conclusion is inferred.</p>
{('<ul class="bars" aria-label="Observed cells by column">' + ''.join(chart) + '</ul>') if chart else ''}
<div class="wrap"><table><caption>Column summaries: minimum / median / maximum</caption><thead><tr><th scope="col">Column</th><th scope="col">Coverage</th><th scope="col">Observed numeric summary</th></tr></thead><tbody>{''.join(stats)}</tbody></table></div></section>'''


def time_series(table, columns, rows):
    """Chart a declared, unique daily series; do not aggregate or bridge missing cells."""
    from datetime import date
    import re
    spec = table.get("series")
    if spec is None:
        return ""
    if (type(spec) is not dict or set(spec) != {"dateColumn", "valueColumn"}
            or any(type(v) is not str or v not in columns for v in spec.values())
            or spec["dateColumn"] == spec["valueColumn"]):
        raise ValueError("series requires distinct known dateColumn and valueColumn")
    title = spec["valueColumn"]
    x, y = columns.index(spec["dateColumn"]), columns.index(title)
    dated = {}
    for row in rows:
        day, val = row[x], row[y]
        if type(day) is not str or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", day):
            raise ValueError("series requires ISO dates YYYY-MM-DD")
        key = date.fromisoformat(day).toordinal()
        if key in dated or (val is not None and type(val) not in (int,float)):
            raise ValueError("series requires unique days and numeric or null values")
        dated[key] = val
    days = sorted(dated)
    usable = [v for v in dated.values() if v is not None]
    if not usable:
        return "<section><h2>Declared daily series</h2><p>No observed numeric values.</p></section>"
    lo, hi = min(usable), max(usable)
    width = max(1, days[-1] - days[0])
    x_at = lambda d: 10 + 480 * (d-days[0])/width
    y_at = lambda v: 50 if lo == hi else 90 - 80 * (v-lo)/(hi-lo)
    plot, previous = [], None
    for d in days:
        v = dated[d]
        if v is None:
            continue
        coords = x_at(d), y_at(v)
        if previous is not None and previous[0] == d - 1:
            a, b = previous[1]
            plot.append(f'<line x1="{a:.3f}" y1="{b:.3f}" x2="{coords[0]:.3f}" y2="{coords[1]:.3f}" stroke="#1e5a89" stroke-width="2"/>')
        plot.append(f'<circle cx="{coords[0]:.3f}" cy="{coords[1]:.3f}" r="2" fill="#1e5a89"/>')
        previous = d, coords
    fig = ''.join(plot)
    return (f'<section><h2>{escape(title)} by day</h2><p>Observed: {len(usable)} supplied days, '
            f'{len(days)-len(usable)} supplied nulls. Range {lo:,.6g} to {hi:,.6g}. '
            f'{date.fromordinal(days[0])} to {date.fromordinal(days[-1])}. Missing dates are not interpolated.</p>'
            f'<svg role="img" aria-label="Observed daily values, raw values in the table below" '
            f'viewBox="0 0 500 100" style="width:100%;max-height:13rem">{fig}</svg></section>')
