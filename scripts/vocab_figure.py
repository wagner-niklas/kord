"""The schema diagram of the KORD vocabulary for the README and the paper: the core classes of a bundle's
graph, grouped into structure (CSVW), meaning (SKOS) and evidence (PROV-O), and the one link that ties them
together: every claim is about a node of the structure or the meaning, and derives from its evidence.

Classes and links are those of bundles/profiles/kord/vocab.jsonld and shapes.ttl as the published bundles use
them (docs/METHOD.md; vocab.md lists all terms). Reused W3C classes are grey, KORD classes blue; a KORD class
aligned to a standard one shows the alignment ("⊑", rdfs:subClassOf). Links inside a group are written in the
boxes as "property → class"; arrows show the evidence chain.

Writes a light and a dark SVG to docs/figures/; no plotting library.

  .venv/bin/python scripts/vocab_figure.py"""
from __future__ import annotations

import sys

from pipeline_figure import FONT, OUT, THEMES, head, text

W, H = 960, 668
BW, BH = 200, 88                       # class box
COLS = {"structure": (36, 254), "meaning": (506, 724)}
ROWS = (130, 228, 326)

# (group, column, row, name, W3C class?, alignment, lines)
CLASSES = [
    ("structure", 0, 0, "csvw:Table", True, None, ["row meaning and grain", "concept → skos:Concept", "foreignKey → kord:Relationship"]),
    ("structure", 1, 0, "csvw:Column", True, None, ["datatype, example values", "belongsToTable → csvw:Table", "profile → kord:Profile"]),
    ("structure", 0, 1, "kord:Relationship", False, "see also csvw:ForeignKey",
     ["source and referenced table", "columnPairs: left and right column", "predicate → owl:ObjectProperty"]),
    ("structure", 1, 1, "kord:Cardinality", False, None, ["minimum and maximum matches", "per side, measured on the data"]),
    ("structure", 0, 2, "kord:LookupAssessment", False, None, ["measured join coverage", "against a kord:LookupPolicy", "binding → kord:Relationship"]),
    ("structure", 1, 2, "kord:Key", False, None, ["primary or alternate key", "keyColumn → csvw:Column"]),
    ("meaning", 0, 0, "skos:Concept", True, None, ["the entity a table denotes", "label and definition", "related by owl:ObjectProperty"]),
    ("meaning", 1, 0, "kord:Mapping", False, None, ["mapsColumn → csvw:Column", "mapsConcept → skos:Concept", "role of the column"]),
    ("meaning", 0, 1, "kord:ValueDictionary", False, "⊑ skos:ConceptScheme", ["dictionaryFor → csvw:Column", "entry → kord:ValueEntry", "valuesComplete"]),
    ("meaning", 1, 1, "kord:ValueEntry", False, "⊑ skos:Concept", ["skos:notation: the stored code", "skos:prefLabel: its meaning"]),
    ("meaning", 0, 2, "kord:Rule", False, None, ["a documented rule in SQL", "usesColumn, operator", "execution result recorded"]),
    ("meaning", 1, 2, "kord:KnowledgeGap", False, None, ["an open question the", "builder could not settle", "about → csvw:Column"]),
]


def cls_box(x, y, w, h, t, name, w3c, align, lines, strong=False):
    fill, stroke = ("box", "line") if w3c else ("tint", "accent")
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{t[fill]}" stroke="{t[stroke]}" '
           f'stroke-width="{1.8 if strong else 1}"/>', text(x + 11, y + 20, name, t, 12.5, "ink", 600)]
    top = y + 40
    if align:
        out.append(text(x + 11, y + 35, align, t, 10, "muted"))
        top = y + 51
    out += [text(x + 11, top + 14 * i, s, t, 10.5) for i, s in enumerate(lines)]
    return out


def arrow(x1, x2, y, t, label, color="line"):
    """A horizontal arrow from x1 to x2 (either direction) with its label above."""
    tip = x2 - 7 if x2 > x1 else x2 + 7
    return [f'<line x1="{x1}" y1="{y}" x2="{tip}" y2="{y}" stroke="{t[color]}" stroke-width="1.5"/>',
            head(x2, y, t, color, "right" if x2 > x1 else "left"),
            text((x1 + x2) / 2, y - 6, label, t, 10, "muted", anchor="middle")]


def svg(theme: str) -> str:
    t = THEMES[theme]
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" {FONT}>',
         '<title>The KORD vocabulary: structure, meaning and the evidence of every claim</title>',
         f'<rect width="{W}" height="{H}" fill="{t["surface"]}"/>',
         text(20, 26, "KORD VOCABULARY: CORE CLASSES OF A BUNDLE", t, 11, "muted", 600)]
    # legend
    lx = 640
    p += [f'<rect x="{lx}" y="15" width="12" height="12" rx="3" fill="{t["box"]}" stroke="{t["line"]}"/>',
          text(lx + 18, 25, "W3C class, reused", t, 10.5),
          f'<rect x="{lx + 140}" y="15" width="12" height="12" rx="3" fill="{t["tint"]}" stroke="{t["accent"]}"/>',
          text(lx + 158, 25, "KORD class", t, 10.5)]

    # the bundle
    p += [f'<rect x="20" y="40" width="{W - 40}" height="44" rx="8" fill="{t["box"]}" stroke="{t["line"]}" stroke-width="1"/>',
          text(32, 58, "dcat:Dataset", t, 12.5, "ink", 600),
          text(32, 75, "one bundle per database: dcterms:hasPart its tables, concepts, value dictionaries and relationships; "
                       "the DCAT catalog lists all bundles of a release", t, 10.5)]

    # structure and meaning
    for group, x0, label in (("structure", 20, "STRUCTURE · CSVW"), ("meaning", 490, "MEANING · SKOS")):
        p += [f'<rect x="{x0}" y="100" width="450" height="326" rx="10" fill="none" stroke="{t["frame"]}" stroke-width="1"/>',
              text(x0 + 16, 120, label, t, 10.5, "muted", 600)]
    for group, col, row, name, w3c, align, lines in CLASSES:
        p += cls_box(COLS[group][col], ROWS[row], BW, BH, t, name, w3c, align, lines)

    # every claim is about a node of the structure or the meaning
    claim_x = 36 + 105
    p += [f'<path d="M36,432 V444 H924 V432" fill="none" stroke="{t["accent"]}" stroke-width="1.5"/>',
          f'<line x1="{claim_x}" y1="490" x2="{claim_x}" y2="451" stroke="{t["accent"]}" stroke-width="1.5"/>',
          f'<path d="M{claim_x},444 l-4,7 h8 Z" fill="{t["accent"]}"/>',
          text(claim_x + 10, 462, "kord:about: a claim states something about any table, column, relationship, concept, "
                                  "value entry or rule", t, 10.5, "ink2")]

    # evidence and provenance
    p += [f'<rect x="20" y="470" width="{W - 40}" height="184" rx="10" fill="none" stroke="{t["frame"]}" stroke-width="1"/>',
          text(924, 486, "EVIDENCE AND PROVENANCE · PROV-O", t, 10.5, "muted", 600, anchor="end")]
    p += cls_box(36, 490, 210, 102, t, "kord:Claim", False, "⊑ prov:Entity; see also schema:Claim",
                 ["statement, lifecycle", "evidenceBasis: declared,", "documented, observed or", "hypothesized"], strong=True)
    p += cls_box(296, 490, 170, 102, t, "kord:Passage", False, "⊑ prov:Entity",
                 ["text quoted verbatim,", "locator, passageSha256"])
    p += cls_box(516, 490, 170, 102, t, "schema:CreativeWork", True, None,
                 ["a source document, or", "the measured snapshot", "of the data"])
    p += cls_box(736, 490, 188, 102, t, "kord:Profile", False, "⊑ prov:Entity",
                 ["row, null and distinct counts,", "frequent values, and the", "SQL that measured them"])
    p += arrow(246, 296, 528, t, "evidence", "accent")
    p += arrow(516, 466, 528, t, "passage")
    p += arrow(736, 686, 528, t, "snapshot")
    for i, (name, line) in enumerate((("kord:Assessment", "assessment: support state"), ("kord:Scope", "scope: snapshot, source"),
                                      ("prov:Activity", "the build step, its prompt"), ("prov:SoftwareAgent", "the builder, its model"))):
        x, w = (36, 296, 516, 736)[i], (210, 170, 170, 188)[i]
        w3c = name.startswith("prov:")
        p += [f'<rect x="{x}" y="606" width="{w}" height="36" rx="7" fill="{t["box" if w3c else "tint"]}" '
              f'stroke="{t["line" if w3c else "accent"]}" stroke-width="1"/>',
              text(x + 11, 621, name, t, 11, "ink", 600), text(x + 11, 635, line, t, 10)]
    p += [f'<line x1="{claim_x}" y1="592" x2="{claim_x}" y2="599" stroke="{t["accent"]}" stroke-width="1.5"/>',
          head(claim_x, 606, t, "accent", "down")]
    p.append("</svg>")
    return "\n".join(p) + "\n"


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    for theme in THEMES:
        path = OUT / f"vocabulary-{theme}.svg"
        path.write_text(svg(theme), encoding="utf-8")
        print(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
