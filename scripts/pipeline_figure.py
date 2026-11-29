"""The overview figure of the paper: what KORD reads, how it builds a bundle, what the
bundle is and who uses it (docs/METHOD.md §0-§3, §5, §9, §12).

Writes a light and a dark SVG to docs/figures/ that the README switches between with <picture>.
No plotting library: the SVG is written directly.

  .venv/bin/python scripts/pipeline_figure.py"""
from __future__ import annotations

import sys
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "docs" / "figures"
THEMES = {
    "light": {"surface": "#fbfcfc", "box": "#f0f4f3", "line": "#bdc7c4", "ink": "#0b0b0b", "ink2": "#4d5553",
              "muted": "#7d8583", "accent": "#009682", "tint": "#e2f2ef", "frame": "#dfe5e3"},
    "dark": {"surface": "#141a19", "box": "#1e2725", "line": "#3e4a47", "ink": "#eef2f1", "ink2": "#bfc8c6",
             "muted": "#838b89", "accent": "#3cc2ac", "tint": "#0e2c28", "frame": "#26302e"},
}
W, H = 960, 424
FONT = 'font-family="system-ui, -apple-system, Segoe UI, sans-serif"'
# columns: inputs, builder (its steps and the repair loop), bundle, consumers
IN_X, IN_W = 20, 160
B_X, B_W = 206, 370
S_X, S_W = 220, 320
K_X, K_W = 598, 210
C_X, C_W = 828, 112
TOP, BOTTOM = 46, 408


def text(x, y, s, t, size=11, ink="ink2", weight=None, anchor="start", extra=""):
    w = f' font-weight="{weight}"' if weight else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{t[ink]}" text-anchor="{anchor}"{w}{extra}>{s}</text>'


def box(x, y, w, h, t, title, lines, fill="box", stroke="line", tag=None):
    titles = [title] if isinstance(title, str) else title
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{t[fill]}" stroke="{t[stroke]}" stroke-width="1"/>']
    out += [text(x + 12, y + 22 + 16 * i, s, t, 13, "ink", 600) for i, s in enumerate(titles)]
    if tag:
        out.append(text(x + w - 10, y + 21, tag, t, 10, "muted", anchor="end"))
    top = y + 41 + 16 * (len(titles) - 1)
    out += [text(x + 12, top + 15 * i, s, t) for i, s in enumerate(lines)]
    return out


def head(x, y, t, color, direction="right"):
    """An arrowhead with its tip at (x, y)."""
    d = {"right": f"M{x},{y} l-7,-4 v8 Z", "left": f"M{x},{y} l7,-4 v8 Z", "down": f"M{x},{y} l-4,-7 h8 Z"}[direction]
    return f'<path d="{d}" fill="{t[color]}"/>'


def svg(theme: str) -> str:
    t = THEMES[theme]
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" {FONT}>',
         '<title>KORD: from a database and its documentation to a bundle of linked, provenance-aware knowledge</title>',
         f'<rect width="{W}" height="{H}" fill="{t["surface"]}"/>']
    for x, s in ((IN_X, "INPUTS, READ ONLY"), (B_X, "BUILDER, ONCE PER DATABASE"), (K_X, "BUNDLE"), (C_X, "USED BY")):
        p.append(text(x, 30, s, t, 11, "muted", 600))

    # inputs; the benchmark tasks are refused by the access guard
    p += box(IN_X, TOP, IN_W, 92, t, "Database", ["schema and data;", "SQLite, MySQL or", "PostgreSQL"])
    p += box(IN_X, 154, IN_W, 76, t, "Documentation", ["description files", "shipped with it"])
    p += [f'<rect x="{IN_X}" y="262" width="{IN_W}" height="74" rx="8" fill="none" stroke="{t["line"]}" stroke-width="1"/>',
          text(IN_X + 12, 284, "Refused", t, 12, "ink2", 600),
          text(IN_X + 12, 302, "benchmark questions,", t), text(IN_X + 12, 317, "hints, reference SQL", t),
          f'<line x1="{IN_X + IN_W}" y1="299" x2="{B_X - 8}" y2="299" stroke="{t["line"]}" stroke-width="1.5"/>',
          f'<line x1="{B_X - 8}" y1="290" x2="{B_X - 8}" y2="308" stroke="{t["ink2"]}" stroke-width="2"/>']
    p += [f'<line x1="{IN_X + IN_W}" y1="84" x2="{S_X - 6}" y2="84" stroke="{t["line"]}" stroke-width="1.5"/>',
          head(S_X, 84, t, "line"),
          f'<path d="M{IN_X + IN_W},192 H{B_X - 6} V112 H{S_X - 6}" fill="none" stroke="{t["line"]}" stroke-width="1.5"/>',
          head(S_X, 112, t, "line")]

    # builder: three steps, the repair loop, and what follows
    p.append(f'<rect x="{B_X}" y="40" width="{B_W}" height="{BOTTOM - 40}" rx="12" fill="none" stroke="{t["frame"]}" stroke-width="1"/>')
    p += box(S_X, 56, S_W, 76, t, "1  Measure", ["structure, value profiles and forms,", "join measurements, source passages"],
             tag="deterministic")
    p += box(S_X, 150, S_W, 76, t, "2  Propose", ["descriptions, codes, units, concepts,", "documented rules, open questions"],
             fill="tint", stroke="accent", tag="language model")
    p += box(S_X, 244, S_W, 92, t, "3  Check and decide", ["quotes verbatim in the passage, codes",
                                                           "counted in the data, rules executed;",
                                                           "each statement gets its evidence basis"], tag="deterministic")
    mid = S_X + S_W / 2
    for y1, y2 in ((132, 150), (226, 244)):
        p += [f'<line x1="{mid}" y1="{y1}" x2="{mid}" y2="{y2 - 6}" stroke="{t["line"]}" stroke-width="1.5"/>',
              head(mid, y2, t, "line", "down")]
    loop = S_X + S_W + 16
    p += [f'<path d="M{S_X + S_W},290 H{loop - 6} Q{loop},290 {loop},284 V194 Q{loop},188 {loop - 6},188 H{S_X + S_W + 7}" '
          f'fill="none" stroke="{t["accent"]}" stroke-width="1.5"/>', head(S_X + S_W, 188, t, "accent", "left"),
          text(loop + 12, 239, "repair", t, 10.5, "muted", anchor="middle", extra=f' transform="rotate(-90 {loop + 12} 239)"')]
    # the method's principles (docs/METHOD.md, introduction)
    p.append(text(S_X, 356, "Principles", t, 10.5, "muted"))
    for i, line in enumerate(("A model proposes; a deterministic check decides.",
                              "A check that cannot be made is recorded as not made.",
                              "Each statement keeps its source, checks and open points.")):
        p.append(text(S_X, 372 + i * 14, line, t, 10.5, "ink2"))

    # bundle
    p += [f'<line x1="{B_X + B_W}" y1="216" x2="{K_X - 6}" y2="216" stroke="{t["accent"]}" stroke-width="1.5"/>',
          head(K_X, 216, t, "accent"),
          f'<rect x="{K_X}" y="{TOP}" width="{K_W}" height="{BOTTOM - TOP}" rx="10" fill="{t["tint"]}" '
          f'stroke="{t["accent"]}" stroke-width="1.5"/>',
          text(K_X + 12, 70, "One bundle per database", t, 13, "ink", 600),
          text(K_X + 12, 88, "conforms to OKF v0.3;", t, 11),
          text(K_X + 12, 102, "71 published for 20 BIRD databases", t, 11)]
    for i, (title, lines) in enumerate((("Markdown wiki", ["pages for tables, values,", "concepts and rules"]),
                                        ("RDF graph", ["YAML-LD headers, SHACL-valid;", "CSVW, SKOS, PROV-O, DCAT"]))):
        y = 114 + i * 82
        p += [f'<rect x="{K_X + 12}" y="{y}" width="{K_W - 24}" height="70" rx="6" fill="{t["surface"]}" '
              f'stroke="{t["line"]}" stroke-width="1"/>',
              text(K_X + 22, y + 20, title, t, 12, "ink", 600),
              text(K_X + 22, y + 38, lines[0], t, 10.5), text(K_X + 22, y + 53, lines[1], t, 10.5)]
    p.append(text(K_X + 12, 296, "Every statement is", t, 11, "ink", 600))
    for i, (label, meaning) in enumerate((("declared", "in the schema"), ("documented", "quoted from docs"),
                                          ("observed", "measured in data"), ("hypothesized", "proposed, checked"))):
        y = 306 + i * 23
        p += [f'<rect x="{K_X + 12}" y="{y}" width="88" height="18" rx="9" fill="{t["surface"]}" stroke="{t["accent"]}" '
              f'stroke-width="1"/>',
              text(K_X + 56, y + 13, label, t, 10.5, "ink", anchor="middle"),
              text(K_X + 108, y + 13, meaning, t, 10, "ink2")]

    # consumers
    for i, (title, lines) in enumerate((("Users", ["read the wiki", "and its sources"]),
                                        (["Knowledge", "graphs"], ["query with", "SPARQL, filter", "by evidence"]),
                                        (["Language", "models"], ["read the bundle", "in the prompt"]))):
        y = TOP + i * 131
        p += box(C_X, y, C_W, 100, t, title, lines)
        p += [f'<line x1="{K_X + K_W}" y1="{y + 50}" x2="{C_X - 6}" y2="{y + 50}" stroke="{t["accent"]}" stroke-width="1.5"/>',
              head(C_X, y + 50, t, "accent")]
    p.append("</svg>")
    return "\n".join(p) + "\n"


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    for theme in THEMES:
        path = OUT / f"pipeline-{theme}.svg"
        path.write_text(svg(theme), encoding="utf-8")
        print(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
