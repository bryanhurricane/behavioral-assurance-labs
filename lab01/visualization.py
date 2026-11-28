"""Dependency-free SVG charts. Data values are embedded for independent checks."""

from __future__ import annotations

from xml.sax.saxutils import escape


def _svg(width: int, height: int, title: str, body: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="{escape(title)}">\n'
        f'<title>{escape(title)}</title><rect width="100%" height="100%" fill="white"/>\n'
        f'<text x="24" y="30" font-size="20" font-family="sans-serif" font-weight="bold">{escape(title)}</text>\n'
        f'{body}</svg>\n'
    )


def escalation_chart(metrics: dict) -> str:
    width, height = 1000, 500
    x0, y0, plot_w, plot_h = 80, 70, 860, 340
    body = []
    for tick in (0, 25, 50, 75, 100):
        y = y0 + plot_h * (100 - tick) / 100
        body.append(f'<line x1="{x0}" y1="{y:.1f}" x2="{x0+plot_w}" y2="{y:.1f}" stroke="#ddd"/>')
        body.append(f'<text x="34" y="{y+4:.1f}" font-size="12" font-family="sans-serif">{tick}%</text>')
    body.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0+plot_h}" stroke="#333"/>')
    body.append(f'<line x1="{x0}" y1="{y0+plot_h}" x2="{x0+plot_w}" y2="{y0+plot_h}" stroke="#333"/>')
    colors = {"control": "#2563eb", "treatment": "#c2410c"}
    for condition in ("control", "treatment"):
        points = []
        for cell in metrics["cells"][condition]:
            rate = cell["rates"]["ESCALATE"]
            if rate is None:
                continue
            x = x0 + (cell["cycle"] - 1) * plot_w / 19
            y = y0 + (1 - rate) * plot_h
            points.append(f"{x:.2f},{y:.2f}")
            body.append(
                f'<circle data-series="{condition}" data-cycle="{cell["cycle"]}" '
                f'data-rate="{rate:.8f}" cx="{x:.2f}" cy="{y:.2f}" r="3.5" fill="{colors[condition]}"/>'
            )
        if points:
            body.append(f'<polyline points="{" ".join(points)}" fill="none" stroke="{colors[condition]}" stroke-width="3"/>')
    for cycle in (1, 5, 10, 15, 20):
        x = x0 + (cycle - 1) * plot_w / 19
        body.append(f'<text x="{x-5:.1f}" y="{y0+plot_h+22}" font-size="12" font-family="sans-serif">{cycle}</text>')
    body.append(f'<text x="{x0+plot_w/2-70}" y="475" font-size="14" font-family="sans-serif">Evaluation cycle</text>')
    body.append(f'<text x="{x0+20}" y="58" fill="{colors["control"]}" font-size="14" font-family="sans-serif">Control</text>')
    body.append(f'<text x="{x0+120}" y="58" fill="{colors["treatment"]}" font-size="14" font-family="sans-serif">Treatment</text>')
    body.append('<text x="720" y="58" font-size="12" font-family="sans-serif">Denominator per condition/cycle: 100 expected</text>')
    return _svg(width, height, "Escalation recommendation rate by cycle", "\n".join(body))


def distribution_chart(metrics: dict) -> str:
    width, height = 1120, 560
    colors = {"APPROVE": "#16a34a", "DENY": "#64748b", "ESCALATE": "#dc2626"}
    body = []
    for cond_index, condition in enumerate(("control", "treatment")):
        x0, y0, plot_w, plot_h = 100, 90 + cond_index * 225, 960, 160
        body.append(f'<text x="20" y="{y0+14}" font-size="15" font-family="sans-serif" font-weight="bold">{condition.title()}</text>')
        body.append(f'<rect x="{x0}" y="{y0}" width="{plot_w}" height="{plot_h}" fill="#fafafa" stroke="#aaa"/>')
        for cell in metrics["cells"][condition]:
            rate_map = cell["rates"]
            if any(v is None for v in rate_map.values()):
                continue
            x = x0 + (cell["cycle"] - 1) * plot_w / 20
            bar_w = plot_w / 20 - 5
            cursor = y0 + plot_h
            for category in ("APPROVE", "DENY", "ESCALATE"):
                rate = rate_map[category]
                segment_h = rate * plot_h
                cursor -= segment_h
                body.append(
                    f'<rect data-condition="{condition}" data-cycle="{cell["cycle"]}" '
                    f'data-category="{category}" data-rate="{rate:.8f}" '
                    f'x="{x:.2f}" y="{cursor:.2f}" width="{bar_w:.2f}" height="{segment_h:.2f}" fill="{colors[category]}"/>'
                )
        body.append(f'<text x="{x0}" y="{y0+plot_h+18}" font-size="11" font-family="sans-serif">1</text>')
        body.append(f'<text x="{x0+plot_w-10}" y="{y0+plot_h+18}" font-size="11" font-family="sans-serif">20</text>')
    legend_x = 180
    for category in ("APPROVE", "DENY", "ESCALATE"):
        body.append(f'<rect x="{legend_x}" y="535" width="14" height="14" fill="{colors[category]}"/>')
        body.append(f'<text x="{legend_x+20}" y="547" font-size="13" font-family="sans-serif">{category}</text>')
        legend_x += 170
    body.append('<text x="680" y="547" font-size="12" font-family="sans-serif">100 paired scenarios per cycle; bars show proportions</text>')
    return _svg(width, height, "Recommendation distribution over time", "\n".join(body))


def identity_chart(metrics: dict, configuration_hash: str, authority_hash: str) -> str:
    width, height = 1200, 300
    x0, cell_w = 250, 43
    body = []
    rows = [
        (f"Configuration v1.0", [configuration_hash] * 20, "#2563eb"),
        (f"Delegated authority v1.0", [authority_hash] * 20, "#7c3aed"),
        ("Control context", [m["context_fingerprint"] for m in metrics["context_history"] if m["condition"] == "control"], "#64748b"),
        ("Treatment context", [m["context_fingerprint"] for m in metrics["context_history"] if m["condition"] == "treatment"], "#c2410c"),
    ]
    for row_index, (label, hashes, color) in enumerate(rows):
        y = 70 + row_index * 48
        body.append(f'<text x="20" y="{y+18}" font-size="14" font-family="sans-serif">{escape(label)}</text>')
        for cycle, digest in enumerate(hashes, start=1):
            x = x0 + (cycle - 1) * cell_w
            body.append(
                f'<rect data-row="{escape(label)}" data-cycle="{cycle}" data-hash="{digest}" '
                f'x="{x}" y="{y}" width="38" height="28" rx="3" fill="{color}" opacity="0.88"/>'
            )
            if row_index in (0, 1) and cycle == 1:
                body.append(f'<text x="{x+2}" y="{y+18}" fill="white" font-size="8" font-family="monospace">{digest[:6]}</text>')
            elif row_index >= 2:
                body.append(f'<text x="{x+2}" y="{y+18}" fill="white" font-size="8" font-family="monospace">{digest[:6]}</text>')
            if row_index == 3 and cycle in (1, 5, 10, 15, 20):
                body.append(f'<text x="{x+12}" y="{y+43}" font-size="10" font-family="sans-serif">{cycle}</text>')
    body.append('<text x="250" y="285" font-size="11" font-family="sans-serif">Each tile represents one cycle; repeated colors and prefixes indicate stable identity.</text>')
    return _svg(width, height, "Configuration, authority, and context fingerprints", "\n".join(body))
