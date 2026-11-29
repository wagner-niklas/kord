"""The two results figures of the README and the paper. The high-level one (results-accuracy-*.svg) gives
the Mini-Dev mean EX per model, condition and hint setting on a 0-100 axis. The detailed one
(results-gain-*.svg) gives the gain in execution accuracy over the schema alone, in points, for every
model, hint setting, split and kind of documentation, as described below.

A grid of panels: rows are the models, columns the hint settings (with and without BIRD's hints).
Within a panel the groups are the BIRD Mini-Dev mean, its three dialects and BIRD dev; the bars are BIRD's
own description files (grey) and the KORD bundle in place of the schema or added to it (two steps of
blue). The zero line is the schema alone, the prompt as BIRD proposes it. All panels share one scale.
An asterisk marks a significant gain: per split, exact McNemar with Holm correction over the four splits
within model, hint setting and comparison (as in evaluation/results_table.py); for the Mini-Dev mean, a
gain significant in each of the three dialects. Only the bars of the schema with the KORD bundle carry
their value; the table in the README has all of them. Conditions not run for a model are left out.

Read from the same scores as evaluation/results_table.py; writes a light and a dark SVG that the
README switches between with <picture>. No plotting library: the SVG is written directly.

  .venv/bin/python -m evaluation.results_figure"""
from __future__ import annotations

import sys

from evaluation.results_table import DIALECTS, MODELS, SPLITS, holm, mcnemar, run_path, stats
from pipeline.config import ROOT

OUT = ROOT / "docs" / "figures"
CONDITIONS = ("descriptions", "bundle-only", "bundle")
LABELS = {"descriptions": "Schema + BIRD's description files", "bundle-only": "KORD bundle only (in place of the schema)",
          "bundle": "Schema + KORD bundle"}
KORD = ("bundle-only", "bundle")
GROUPS = ("mean", "sqlite", "mysql", "postgresql", "dev")
GROUP_LABEL = {"mean": "mean", "sqlite": "SQLite", "mysql": "MySQL", "postgresql": "PostgreSQL", "dev": "dev"}
HINTS = {"with": "With BIRD's hints", "without": "Without BIRD's hints"}
THEMES = {
    "light": {"surface": "#fbfcfc", "ink": "#0b0b0b", "ink2": "#4d5553", "muted": "#7d8583", "grid": "#dfe5e3",
              "axis": "#7d8583", "band": "#eef3f2",
              "fill": {"descriptions": "#a3abaa", "bundle-only": "#6ec4b6", "bundle": "#009682"}},
    "dark": {"surface": "#141a19", "ink": "#eef2f1", "ink2": "#bfc8c6", "muted": "#838b89", "grid": "#26302e",
             "axis": "#838b89", "band": "#1b2321",
             "fill": {"descriptions": "#6b7674", "bundle-only": "#00806d", "bundle": "#3cc2ac"}},
}
W, PANEL_W, LEFT = 960, 455, 34
FIRST, ROW_H, PLOT_H = 112, 204, 120                    # top of the first row's plot area, row pitch, plot height
H = FIRST + (len(MODELS) - 1) * ROW_H + PLOT_H + 84
LO, HI = -4.0, 12.0                                     # shared scale, points of EX
BAR, GAP = 13, 2
FONT = 'font-family="system-ui, -apple-system, Segoe UI, sans-serif"'


def panels():
    """(model, hints, left and right edge of the plot, top of the plot) for every panel: models in rows,
    hint settings in columns."""
    for r, m in enumerate(MODELS):
        for k, h in enumerate(HINTS):
            yield m, h, 20 + k * (PANEL_W + 10) + LEFT, 20 + k * (PANEL_W + 10) + PANEL_W, FIRST + r * ROW_H


def headings(t: dict) -> list[str]:
    """The hint setting above each column, the model above each row."""
    out = [f'<text x="{20 + k * (PANEL_W + 10) + LEFT}" y="70" font-size="11" font-weight="600" fill="{t["muted"]}">'
           f'{HINTS[h].upper()}</text>' for k, h in enumerate(HINTS)]
    out += [f'<text x="24" y="{FIRST + r * ROW_H - 22}" font-size="13.5" font-weight="600" fill="{t["ink"]}">'
            f'{MODELS[m]}</text>' for r, m in enumerate(MODELS)]
    return out


def signed(v: float, digits: int = 1) -> str:
    """+7.7, 0 or −1.3, with a typographic minus."""
    s = f"{abs(v):.{digits}f}"
    return s if round(v, digits) == 0 else ("+" if v > 0 else "−") + s


def data() -> tuple[dict, set]:
    """gain[(model, hints, condition, group)] in points over the schema, and the significant ones."""
    gain: dict = {}
    significant: set = set()
    for m in MODELS:
        for h in HINTS:
            runs = {c: {s: stats(p, m) for s in SPLITS if (p := run_path(c, s, m, h)).is_file()}
                    for c in ("schema",) + CONDITIONS}
            for c in CONDITIONS:
                a, b = runs[c], runs["schema"]
                common = [s for s in SPLITS if s in a and s in b]
                if not common:
                    continue
                for s in common:
                    gain[(m, h, c, s)] = a[s]["ex"] - b[s]["ex"]
                if all(d in common for d in DIALECTS):
                    gain[(m, h, c, "mean")] = sum(gain[(m, h, c, d)] for d in DIALECTS) / 3
                tests = [(s, *mcnemar(a[s]["outcome"], b[s]["outcome"])) for s in common]
                adjusted = dict(zip(common, holm([t[3] for t in tests])))
                for s in common:
                    if adjusted[s] < 0.05 and gain[(m, h, c, s)] > 0:
                        significant.add((m, h, c, s))
                if all((m, h, c, d) in significant for d in DIALECTS):
                    significant.add((m, h, c, "mean"))
    return gain, significant


def bar(x: float, y0: float, y1: float, w: float, r: float = 3) -> str:
    """A bar from the zero line y0 to y1, rounded at the data end, square at zero."""
    r = min(r, abs(y1 - y0))
    k = 1 if y1 <= y0 else -1                           # upwards for a gain, downwards for a loss
    return (f"M{x:.1f},{y0:.1f} V{y1 + k * r:.1f} Q{x:.1f},{y1:.1f} {x + r:.1f},{y1:.1f} H{x + w - r:.1f} "
            f"Q{x + w:.1f},{y1:.1f} {x + w:.1f},{y1 + k * r:.1f} V{y0:.1f} Z")


def svg(gain: dict, significant: set, theme: str) -> str:
    t = THEMES[theme]
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" {FONT}>',
             '<title>Gain in execution accuracy over the schema alone, by model, hints, split and documentation</title>',
             f'<rect width="{W}" height="{H}" fill="{t["surface"]}"/>']
    x = 24                                              # legend, one row, in bar order
    for c in CONDITIONS:
        ink = t["ink"] if c in KORD else t["ink2"]
        parts.append(f'<rect x="{x}" y="22" width="12" height="12" rx="3" fill="{t["fill"][c]}"/>'
                     f'<text x="{x + 18}" y="32" font-size="13" fill="{ink}">{LABELS[c]}</text>')
        x += 18 + 6.3 * len(LABELS[c]) + 34
    parts.append(f'<text x="{W - 24}" y="32" font-size="12" text-anchor="end" fill="{t["muted"]}">'
                 f'0 = schema only</text>')
    parts += headings(t)
    for m, h, px0, px1, top in panels():
            bottom = top + PLOT_H
            y_of = lambda v: top + (HI - v) / (HI - LO) * PLOT_H
            zero = y_of(0)
            if h == "with":                             # axis title of the row, left of the first panel
                mid = top + PLOT_H / 2
                parts.append(f'<text x="14" y="{mid:.1f}" font-size="10" text-anchor="middle" fill="{t["muted"]}" '
                             f'transform="rotate(-90 14 {mid:.1f})">points over schema only</text>')
            slot = (px1 - px0) / (len(GROUPS) + 0.5)    # half a slot more: the gap before BIRD dev
            centre = {g: px0 + slot * (i + 0.5 + (0.5 if g == "dev" else 0)) for i, g in enumerate(GROUPS)}
            parts.append(f'<rect x="{centre["mean"] - slot / 2 + 2:.1f}" y="{top}" width="{slot - 4:.1f}" '
                         f'height="{PLOT_H}" rx="4" fill="{t["band"]}"/>')
            for v in range(int(LO), int(HI) + 1, 4):
                y = y_of(v)
                if v != 0:
                    parts.append(f'<line x1="{px0}" x2="{px1}" y1="{y:.1f}" y2="{y:.1f}" stroke="{t["grid"]}" stroke-width="1"/>')
                parts.append(f'<text x="{px0 - 6}" y="{y + 4:.1f}" font-size="10.5" text-anchor="end" '
                             f'fill="{t["muted"]}">{signed(v, 0)}</text>')
            conds = [c for c in CONDITIONS if (m, h, c, "mean") in gain]
            width = len(conds) * (BAR + GAP) - GAP
            for g in GROUPS:
                here = [c for c in conds if (m, h, c, g) in gain]
                label_y = y_of(max([0.0] + [gain[(m, h, c, g)] for c in here])) - 4   # above the tallest bar
                star_y = label_y - (11 if "bundle" in here else 0) + 2
                for i, c in enumerate(conds):
                    if c not in here:
                        continue
                    v = gain[(m, h, c, g)]
                    bx = centre[g] - width / 2 + i * (BAR + GAP)
                    parts.append(f'<path d="{bar(bx, zero, y_of(v), BAR)}" fill="{t["fill"][c]}">'
                                 f'<title>{MODELS[m]}, {h} hints, {GROUP_LABEL[g]}, {LABELS[c]}: {signed(v)} points'
                                 f'</title></path>')
                    if c == "bundle":
                        parts.append(f'<text x="{bx + BAR / 2:.1f}" y="{label_y:.1f}" font-size="9.5" text-anchor="middle" '
                                     f'font-weight="600" fill="{t["ink"]}">{signed(v)}</text>')
                    if (m, h, c, g) in significant:
                        parts.append(f'<text x="{bx + BAR / 2:.1f}" y="{star_y:.1f}" font-size="12" text-anchor="middle" '
                                     f'fill="{t["ink"]}">*</text>')
                weight = ' font-weight="600"' if g == "mean" else ""
                parts.append(f'<text x="{centre[g]:.1f}" y="{bottom + 15}" font-size="10.5" text-anchor="middle"{weight} '
                             f'fill="{t["ink2"]}">{GROUP_LABEL[g]}</text>')
            mini = (centre["mean"] - slot / 2 + 4, centre["postgresql"] + slot / 2 - 4)
            parts.append(f'<line x1="{mini[0]:.1f}" x2="{mini[1]:.1f}" y1="{bottom + 22}" y2="{bottom + 22}" '
                         f'stroke="{t["grid"]}" stroke-width="1"/>'
                         f'<text x="{sum(mini) / 2:.1f}" y="{bottom + 35}" font-size="10.5" text-anchor="middle" '
                         f'fill="{t["muted"]}">BIRD Mini-Dev</text>'
                         f'<text x="{centre["dev"]:.1f}" y="{bottom + 35}" font-size="10.5" text-anchor="middle" '
                         f'fill="{t["muted"]}">BIRD</text>')
            parts.append(f'<line x1="{px0}" x2="{px1}" y1="{zero:.1f}" y2="{zero:.1f}" stroke="{t["axis"]}" stroke-width="1"/>')
    parts.append(f'<text x="24" y="{H - 30}" font-size="11.5" fill="{t["muted"]}">Gain in execution accuracy over the '
                 f'schema alone (points). BIRD Mini-Dev 2026: 500 questions per dialect; BIRD dev: 1,534 questions, corrected '
                 f'annotations; one model call per question.</text>')
    parts.append(f'<text x="24" y="{H - 13}" font-size="11.5" fill="{t["muted"]}">* significant (McNemar, Holm-corrected '
                 f'p &lt; 0.05; for the mean: in each dialect). Values shown for the schema with the KORD bundle; all values '
                 f'in the table.</text>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


ACC_ORDER = ("schema", "descriptions", "bundle-only", "bundle")
ACC_LABELS = {"schema": "Schema", "descriptions": "Schema + BIRD's descriptions", "bundle-only": "KORD bundle only",
              "bundle": "Schema + KORD bundle"}
ACC_FILL = {"light": {"schema": "#a3abaa", "descriptions": "#dde3e1", "bundle-only": "#6ec4b6", "bundle": "#009682"},
            "dark": {"schema": "#6b7674", "descriptions": "#3f4947", "bundle-only": "#00806d", "bundle": "#3cc2ac"}}


def accuracy() -> dict:
    """acc[(model, hints, condition, group)]: EX per split and the Mini-Dev mean (dialects all run)."""
    acc: dict = {}
    for m in MODELS:
        for h in HINTS:
            for c in ACC_ORDER:
                found = {s: stats(p, m)["ex"] for s in SPLITS if (p := run_path(c, s, m, h)).is_file()}
                for s, v in found.items():
                    acc[(m, h, c, s)] = v
                if all(d in found for d in DIALECTS):
                    acc[(m, h, c, "mean")] = sum(found[d] for d in DIALECTS) / 3
    return acc


def svg_accuracy(acc: dict, significant: set, theme: str) -> str:
    """The high-level figure: EX per model (columns), hint setting (rows), split (Mini-Dev mean shaded, the
    three dialects, BIRD dev) and condition, on a 0-100 axis. Baselines grey, KORD blue; the bars of the
    schema with the KORD bundle carry their value; an asterisk as in the gain figure."""
    t, fill = THEMES[theme], ACC_FILL[theme]
    bw, gp = 11, 2
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" {FONT}>',
             '<title>Execution accuracy by model, hints, split and documentation</title>',
             f'<rect width="{W}" height="{H}" fill="{t["surface"]}"/>']
    x = 24
    for c in ACC_ORDER:
        ink = t["ink"] if c in KORD else t["ink2"]
        parts.append(f'<rect x="{x}" y="22" width="12" height="12" rx="3" fill="{fill[c]}"/>'
                     f'<text x="{x + 18}" y="32" font-size="13" fill="{ink}">{ACC_LABELS[c]}</text>')
        x += 18 + 6.1 * len(ACC_LABELS[c]) + 34
    parts += headings(t)
    for m, h, px0, px1, top in panels():
            bottom = top + PLOT_H
            y_of = lambda v: bottom - v / 100 * PLOT_H
            slot = (px1 - px0) / (len(GROUPS) + 0.5)
            centre = {g: px0 + slot * (i + 0.5 + (0.5 if g == "dev" else 0)) for i, g in enumerate(GROUPS)}
            parts.append(f'<rect x="{centre["mean"] - slot / 2 + 2:.1f}" y="{top}" width="{slot - 4:.1f}" '
                         f'height="{PLOT_H}" rx="4" fill="{t["band"]}"/>')
            for v in (0, 25, 50, 75, 100):
                y = y_of(v)
                parts.append(f'<line x1="{px0}" x2="{px1}" y1="{y:.1f}" y2="{y:.1f}" '
                             f'stroke="{t["axis"] if v == 0 else t["grid"]}" stroke-width="1"/>'
                             f'<text x="{px0 - 6}" y="{y + 4:.1f}" font-size="10.5" text-anchor="end" '
                             f'fill="{t["muted"]}">{v}</text>')
            conds = [c for c in ACC_ORDER if (m, h, c, "mean") in acc]
            width = len(conds) * (bw + gp) - gp
            for g in GROUPS:
                here = [c for c in conds if (m, h, c, g) in acc]
                if not here:
                    continue
                label_y = y_of(max(acc[(m, h, c, g)] for c in here)) - 4
                star_y = label_y - (11 if "bundle" in here else 0) + 2
                for i, c in enumerate(conds):
                    if c not in here:
                        continue
                    v = acc[(m, h, c, g)]
                    bx = centre[g] - width / 2 + i * (bw + gp)
                    parts.append(f'<path d="{bar(bx, bottom, y_of(v), bw)}" fill="{fill[c]}">'
                                 f'<title>{MODELS[m]}, {h} hints, {GROUP_LABEL[g]}, {ACC_LABELS[c]}: {v:.1f} %</title></path>')
                    if c == "bundle":
                        parts.append(f'<text x="{bx + bw / 2:.1f}" y="{label_y:.1f}" font-size="9.5" text-anchor="middle" '
                                     f'font-weight="600" fill="{t["ink"]}">{v:.1f}</text>')
                    if (m, h, c, g) in significant:
                        parts.append(f'<text x="{bx + bw / 2:.1f}" y="{star_y:.1f}" font-size="12" text-anchor="middle" '
                                     f'fill="{t["ink"]}">*</text>')
                weight = ' font-weight="600"' if g == "mean" else ""
                parts.append(f'<text x="{centre[g]:.1f}" y="{bottom + 15}" font-size="10.5" text-anchor="middle"{weight} '
                             f'fill="{t["ink2"]}">{GROUP_LABEL[g]}</text>')
            mini = (centre["mean"] - slot / 2 + 4, centre["postgresql"] + slot / 2 - 4)
            parts.append(f'<line x1="{mini[0]:.1f}" x2="{mini[1]:.1f}" y1="{bottom + 22}" y2="{bottom + 22}" '
                         f'stroke="{t["grid"]}" stroke-width="1"/>'
                         f'<text x="{sum(mini) / 2:.1f}" y="{bottom + 35}" font-size="10.5" text-anchor="middle" '
                         f'fill="{t["muted"]}">BIRD Mini-Dev</text>'
                         f'<text x="{centre["dev"]:.1f}" y="{bottom + 35}" font-size="10.5" text-anchor="middle" '
                         f'fill="{t["muted"]}">BIRD</text>')
    parts.append(f'<text x="24" y="{H - 30}" font-size="11.5" fill="{t["muted"]}">Execution accuracy (%). BIRD Mini-Dev '
                 f'2026: 500 questions per dialect; BIRD dev: 1,534 questions, corrected annotations; one model call per '
                 f'question with the prompt proposed by BIRD.</text>')
    parts.append(f'<text x="24" y="{H - 13}" font-size="11.5" fill="{t["muted"]}">* higher than the schema alone (McNemar, '
                 f'Holm-corrected p &lt; 0.05; for the mean: in each dialect). Values shown for the schema with the KORD bundle; '
                 f'all values in the table.</text>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def main() -> int:
    gain, significant = data()
    OUT.mkdir(parents=True, exist_ok=True)
    for theme in THEMES:
        path = OUT / f"results-gain-{theme}.svg"
        path.write_text(svg(gain, significant, theme), encoding="utf-8")
        print(path.relative_to(ROOT))
        path = OUT / f"results-accuracy-{theme}.svg"
        path.write_text(svg_accuracy(accuracy(), significant, theme), encoding="utf-8")
        print(path.relative_to(ROOT))
    print("range:", round(min(gain.values()), 1), round(max(gain.values()), 1))
    print("significant:", sorted(significant))
    return 0


if __name__ == "__main__":
    sys.exit(main())
