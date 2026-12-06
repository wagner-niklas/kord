"""Audit of the bundle statements: how often is a statement correct, by its evidence basis?

Population: every kord:Claim of the bundles of a split whose evidenceBasis is "documented" (taken
from a source passage) or "hypothesized" (proposed by the builder model). A stratified random sample
(fixed seed, at most CAP statements per table and basis, so that one wide table cannot dominate) is
judged by a separate model and, with the same sheet, by people. Both see the statement, what it is
about and the evidence the builder had for it: the cited source passage (if any), BIRD's description
file of each table involved, a profile of each column involved computed afresh from the database
and, for statements about a table or concept, its declared schema and sample rows. They do not see
the statement's evidence basis, extraction method, lifecycle or checks, so the labels cannot steer
the verdict. Both get the same rule and the same two worked examples: decide from the evidence
shown, and use general knowledge only to read it, not to fill gaps it leaves open. Verdicts:
correct, partly (core right, a detail wrong or unsupported), wrong (contradicted by the evidence),
unverifiable (the evidence does not decide it).

  .venv/bin/python -m evaluation.statement_audit run --name bird-mini-dev-sqlite
  .venv/bin/python -m evaluation.statement_audit summary --name bird-mini-dev-sqlite
  .venv/bin/python -m evaluation.statement_audit sheet --name bird-mini-dev-sqlite --out <review.md>
  .venv/bin/python -m evaluation.statement_audit agreement --dir results/statement-audit"""
from __future__ import annotations

import argparse
import json
import random
import re
import sqlite3
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

import rdflib

from evaluation.fixed_prompt_dev import env
from pipeline.config import BUNDLE_DIR, ROOT, WORK_DIR
from pipeline.sources import _decode

K = rdflib.Namespace("https://w3id.org/kord/vocab/")
CSVW = rdflib.Namespace("http://www.w3.org/ns/csvw#")
DCT = rdflib.Namespace("http://purl.org/dc/terms/")
SKOS = rdflib.Namespace("http://www.w3.org/2004/02/skos/core#")
WORK = WORK_DIR / "statement-audit"
BASES = ("documented", "hypothesized")
VERDICTS = ("correct", "partly", "wrong", "unverifiable")
CAP = 3            # statements per table and basis in the sample
MAX_TABLES = 3     # description files shown per statement
MAX_COLUMNS = 5    # column profiles shown per statement
SAMPLE_ROWS = 5
SAMPLE_COLUMNS = 20
# the two worked examples (california_schools, Mini-Dev SQLite), never part of the sample
EXAMPLES = (("satscores#col-numtsttakr-description", "correct",
             "The cited passage says exactly this, and the profile fits it: whole numbers from 0 upwards, no NULLs."),
            ("satscores#col-rtype-description", "unverifiable",
             "The column holds only 'S' and 'D', but neither the description file (which calls rtype 'unuseful') nor anything else "
             "shown says what the two letters mean. The reading is plausible, but the evidence does not decide it, so it is not "
             "correct; and nothing contradicts it, so it is not wrong."))
RULE = """Decide only from the evidence shown whether the statement is true for this database. Use your own
knowledge of the domain only to read the evidence, not to fill gaps it leaves open. The verdicts:
- correct: the evidence supports the whole statement.
- partly: the core is supported, but a detail is wrong or not supported.
- wrong: the evidence contradicts the statement.
- unverifiable: the evidence does not allow a decision."""
OTHER_CASES = """Other cases: a statement whose core holds but which adds a detail the evidence does not support
(for example a unit that nowhere appears) is partly; a statement the evidence contradicts (for
example "never NULL" when the profile shows NULLs) is wrong."""
JUDGE = """You check one statement from an automatically built description of a relational database.
{rule}

Two worked examples:
{examples}

{other}

Now the statement to check.

Statement: {statement}

It is about: {subject}

Evidence:
{evidence}

Answer with JSON only: {{"verdict": "correct" | "partly" | "wrong" | "unverifiable", "reason": "<one sentence>"}}"""


def database_path(database: str) -> Path:
    return ROOT / "external" / "data" / "bird-mini-dev" / "sqlite" / database / f"{database}.sqlite"


def claims(split: str) -> list[dict[str, Any]]:
    """Every documented or hypothesized claim with the tables and columns its subject involves."""
    out = []
    for path in sorted((BUNDLE_DIR / split).glob("*/graph/context.ttl")):
        g = rdflib.Graph()
        g.parse(path)
        database = path.parent.parent.name.replace("-", "_")

        def column(col: Any) -> tuple[str, str] | None:
            table = g.value(col, K.belongsToTable)
            name = g.value(col, CSVW.name)
            return (str(g.value(table, DCT.title)), str(name)) if table is not None and name is not None else None
        for c in g.subjects(rdflib.RDF.type, K.Claim):
            basis = str(g.value(c, K.evidenceBasis) or "")
            if basis not in BASES:
                continue
            about = g.value(c, K.about)
            kind = str(g.value(about, rdflib.RDF.type) or "").rsplit("/", 1)[-1].rsplit("#", 1)[-1]
            label = str(g.value(about, rdflib.RDFS.label) or g.value(about, SKOS.prefLabel) or g.value(about, DCT.title) or "")
            if kind == "Column":
                cols = [about]
            elif kind == "ValueEntry":
                cols = [g.value(g.value(about, K.inDictionary), K.dictionaryFor)]
            elif kind == "Concept":
                cols = [g.value(b, K.mapsColumn) for b in g.subjects(K.mapsConcept, about)]
            elif kind == "Rule":
                cols = list(g.objects(about, K.usesColumn))
            elif kind == "Relationship":
                cols = [x for p in g.objects(about, K.columnPairs) for x in (g.value(p, K.leftColumn), g.value(p, K.rightColumn))]
            else:
                cols = []
            columns = sorted({x for x in (column(col) for col in cols if col is not None) if x})
            tables = [str(g.value(about, DCT.title))] if kind == "Table" else []
            if kind == "Concept":
                tables += sorted(str(g.value(t, DCT.title)) for t in g.subjects(K.concept, about))
            if kind == "Relationship":
                tables += [str(g.value(g.value(about, p), DCT.title)) for p in (K.sourceTable, K.referencedTable)]
            tables = list(dict.fromkeys(tables + [t for t, _ in columns]))
            passage = g.value(c, K.evidence)
            out.append({"id": str(c), "database": database, "basis": basis, "statement": str(g.value(c, K.statement)),
                        "kind": kind, "about": str(about), "label": label, "tables": tables, "columns": columns,
                        "passage": str(g.value(passage, K.text) or "") if passage is not None else ""})
    return out


def profile(database: str, table: str, column: str) -> str:
    conn = sqlite3.connect(f"file:{database_path(database)}?mode=ro", uri=True)
    try:
        t, c = table.replace('"', '""'), column.replace('"', '""')
        rows, nulls, distinct = conn.execute(f'SELECT COUNT(*), SUM("{c}" IS NULL), COUNT(DISTINCT "{c}") FROM "{t}"').fetchone()
        top = conn.execute(f'SELECT "{c}", COUNT(*) FROM "{t}" WHERE "{c}" IS NOT NULL GROUP BY 1 ORDER BY 2 DESC LIMIT 12').fetchall()
        lo, hi = conn.execute(f'SELECT MIN("{c}"), MAX("{c}") FROM "{t}"').fetchone()
        typ = next((r[2] for r in conn.execute(f'PRAGMA table_info("{t}")') if r[1] == column), "")
        values = ", ".join(f"{str(v)[:60]!r} ({n})" for v, n in top)
        return (f"Data profile of {table}.{column} (declared type {typ}): {rows} rows, {nulls} NULL, {distinct} distinct values, "
                f"minimum {str(lo)[:40]!r}, maximum {str(hi)[:40]!r}; most frequent values: {values}")
    finally:
        conn.close()


def description_file(database: str, table: str) -> str:
    files = {p.stem.strip().lower(): p for p in (database_path(database).parent / "database_description").glob("*.csv")}
    path = files.get(table.lower())
    return f"Description file of table {table} ({path.name}):\n{_decode(path.read_bytes()).strip()}" if path else \
        f"Description file of table {table}: none."


def table_view(database: str, table: str) -> str:
    """Declared schema and sample rows of a table (its first SAMPLE_COLUMNS columns)."""
    conn = sqlite3.connect(f"file:{database_path(database)}?mode=ro", uri=True)
    try:
        t = table.replace('"', '""')
        ddl = conn.execute("SELECT sql FROM sqlite_master WHERE type = 'table' AND name = ?", (table,)).fetchone()
        names = [r[1] for r in conn.execute(f'PRAGMA table_info("{t}")')]
        shown = names[:SAMPLE_COLUMNS]
        rows = conn.execute(f'SELECT {", ".join(chr(34) + n.replace(chr(34), chr(34) * 2) + chr(34) for n in shown)} '
                            f'FROM "{t}" LIMIT {SAMPLE_ROWS}').fetchall()
        more = f", first {len(shown)} of {len(names)} columns" if len(names) > len(shown) else ""
        lines = [f"Declared schema of table {table}:\n{(ddl[0] if ddl else '').strip()}",
                 f"{len(rows)} sample rows of table {table} ({', '.join(shown)}{more}):"]
        lines += ["(" + ", ".join("NULL" if v is None else repr(str(v)[:40]) for v in r) + ")" for r in rows]
        return "\n".join(lines)
    finally:
        conn.close()


def evidence(c: dict[str, Any]) -> tuple[str, str]:
    """What the subject is, and the evidence the builder had for the statement."""
    if c["kind"] == "Column" and c["columns"]:
        table, col = c["columns"][0]
        subject = f"column {col} of table {table} in database {c['database']}"
    else:
        subject = f"{c['kind'].lower()} '{c['label']}' in database {c['database']}"
    parts = [f"Source passage cited: {c['passage']}" if c["passage"] else "No source passage is cited."]
    parts += [description_file(c["database"], t) for t in c["tables"][:MAX_TABLES]]
    if c["kind"] in ("Table", "Concept", "Relationship"):
        parts += [table_view(c["database"], t) for t in c["tables"][:2]]
    parts += [profile(c["database"], t, col) for t, col in c["columns"][:MAX_COLUMNS]]
    return subject, "\n\n".join(p for p in parts if p)


def examples(population: list[dict[str, Any]]) -> list[dict[str, Any]]:
    by_key = {c["id"].rsplit("/", 1)[-1]: c for c in population if c["database"] == "california_schools"}
    out = []
    for key, verdict, reason in EXAMPLES:
        c = by_key[key]
        subject, ev = evidence(c)
        out.append({"id": c["id"], "statement": c["statement"], "subject": subject, "evidence": ev, "verdict": verdict, "reason": reason})
    return out


def example_text(ex: list[dict[str, Any]]) -> str:
    return "\n\n".join(f"Example {i}\nStatement: {e['statement']}\nIt is about: {e['subject']}\nEvidence:\n{e['evidence']}\n"
                       f"Verdict: {e['verdict']}. Reason: {e['reason']}" for i, e in enumerate(ex, 1))


def draw(population: list[dict[str, Any]], per_basis: int, seed: int, excluded: set[str]) -> list[dict[str, Any]]:
    """Per basis, a random sample of statements, at most CAP per table."""
    rng = random.Random(seed)
    sample = []
    for basis in BASES:
        group = sorted((c for c in population if c["basis"] == basis and c["id"] not in excluded), key=lambda c: c["id"])
        rng.shuffle(group)
        per_table: Counter = Counter()
        for c in group:
            key = (c["database"], c["tables"][0] if c["tables"] else c["label"])
            if per_table[key] < CAP:
                per_table[key] += 1
                sample.append(c)
                if sum(per_table.values()) == per_basis:
                    break
    return sample


def parse_verdict(text: str) -> dict[str, str]:
    """The judge's verdict and reason; read field by field, so that a reply that is not strict JSON (or is
    wrapped in a code fence) still counts."""
    text = re.sub(r"^```[a-z]*\s*|\s*```\s*$", "", text.strip())
    verdict = re.search(r'"verdict"\s*:\s*"(correct|partly|wrong|unverifiable)"', text)
    reason = re.search(r'"reason"\s*:\s*"(.*?)"\s*\}?\s*$', text, re.S)
    return {"verdict": verdict.group(1) if verdict else "unparsed",
            "reason": (reason.group(1) if reason else text)[:400]}


def run(args: argparse.Namespace) -> int:
    out = WORK / args.name
    if (out / "review-key.json").exists():
        raise SystemExit("This audit already has a human review key. Use a new --name for a new judge run.")
    import anthropic
    e = env()
    client = anthropic.Anthropic(api_key=e.get("OPENAI_API_KEY_EVAL", ""), base_url="https://api.anthropic.com", max_retries=5, timeout=300)
    population = claims(args.split)
    ex = examples(population)
    sample = draw(population, args.per_basis, args.seed, {x["id"] for x in ex})
    out.mkdir(parents=True, exist_ok=True)
    prompt = JUDGE.replace("{rule}", RULE).replace("{examples}", example_text(ex)).replace("{other}", OTHER_CASES)
    (out / "design.json").write_text(json.dumps({
        "split": args.split, "seed": args.seed, "perBasis": args.per_basis, "capPerTable": CAP, "judge": args.model,
        "population": {b: sum(c["basis"] == b for c in population) for b in BASES}, "examples": ex, "prompt": prompt},
        indent=1, ensure_ascii=False) + "\n")

    def judge(c: dict[str, Any]) -> dict[str, Any]:
        subject, ev = evidence(c)
        r = client.messages.create(model=args.model, max_tokens=600, messages=[{"role": "user", "content":
            prompt.replace("{statement}", c["statement"]).replace("{subject}", subject).replace("{evidence}", ev)}])
        verdict = parse_verdict("".join(b.text for b in r.content if b.type == "text"))
        return {**c, "subjectShown": subject, "evidenceShown": ev, **verdict,
                "tokens": {"input": r.usage.input_tokens, "output": r.usage.output_tokens}}

    with ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(judge, sample))
    (out / "verdicts.json").write_text(json.dumps(results, indent=1, ensure_ascii=False) + "\n")
    return summary(args)


def summary(args: argparse.Namespace) -> int:
    results = json.loads((WORK / args.name / "verdicts.json").read_text())
    print("| Evidence basis | Judged | " + " | ".join(VERDICTS) + " | Correct or partly |\n|---|---:|" + "---:|" * (len(VERDICTS) + 1))
    for basis in BASES:
        rows = [r for r in results if r["basis"] == basis]
        n = len(rows)
        counts = [sum(r.get("verdict") == v for r in rows) for v in VERDICTS]
        print(f"| {basis} | {n} | " + " | ".join(f"{k} ({100 * k / n:.0f} %)" for k in counts) +
              f" | {100 * (counts[0] + counts[1]) / n:.0f} % |")
    unparsed = sum(r.get("verdict") not in VERDICTS for r in results)
    tokens = sum(r["tokens"]["input"] for r in results), sum(r["tokens"]["output"] for r in results)
    print(f"\n{unparsed} unparsed; judge tokens: {tokens[0]:,} in, {tokens[1]:,} out")
    return 0


SHEET_HEAD = """# Review of the statement audit

## What this is

KORD builds, for each database, statements about what its data mean, for example what a column
holds or what a code stands for. Some statements are taken from the documentation that comes with
the database, others are proposed by a language model. The paper reports how often these
statements are correct. A language model has judged a random sample of {n} statements from the
BIRD Mini-Dev SQLite bundles. This sheet asks people to judge the same statements with the same
instructions, so that the paper can report how well the model's judgement agrees with human
judgement.

## What you see for each statement

Exactly what the model judge saw:

- **Statement**: the statement to check.
- **About**: the database, table and column (or other element) it concerns.
- **Evidence**: what the system had when it made the statement: the source passage it cites, if
  any; the description file that comes with the database for each table involved; a profile of
  each column involved, computed directly from the database (row count, NULLs, distinct values,
  minimum, maximum, most frequent values); and, for statements about a whole table or a concept,
  the table's declared schema and a few sample rows.

You do not see where the statement came from, how it was made or checked, or what the model
decided. The order is shuffled. Please do not look these up in the bundles or the repository
before you have finished, and do not discuss individual statements with another reviewer.

## What to decide

{rule}

Write one of the four words after **Decision**. A short reason is welcome, above all for partly,
wrong and unverifiable, but not required.

## How to work

- Each reviewer works on their own copy of this file, named `review-<initials>.md`, and writes
  their name or initials after **Reviewer** below.
- Expect about one to two minutes per statement, two to three hours in total. You can stop and
  continue at any point. Long evidence blocks need not be read in full; look for the lines about
  the subject.
- When you are done, return your copy. The agreement with the model judge and between reviewers
  (Cohen's kappa) is then computed; the answers stay anonymous in the paper.

**Reviewer:**

---

## Two worked examples (not part of the {n})

These two statements are not in the sample. They show how a decision is made from the evidence
alone; the model judge saw the same two examples.

"""


def block(title: str, statement: str, subject: str, ev: str, decision: str = "", reason: str = "") -> str:
    return (f"{title}\n\n**Statement:** {statement.strip()}\n\n**About:** {subject.strip()}\n\n**Evidence:**\n\n```text\n{ev.strip()}\n```\n\n"
            f"**Decision:**{' ' + decision if decision else ''}\n\n**Reason (optional):**{' ' + reason if reason else ''}\n")


def sheet(args: argparse.Namespace) -> int:
    """The review sheet for people (shuffled, without labels or verdicts) and, apart, its answer key."""
    design = json.loads((WORK / args.name / "design.json").read_text())
    results = json.loads((WORK / args.name / "verdicts.json").read_text())
    items = list(results)
    random.Random(args.shuffle_seed).shuffle(items)
    rule = design["prompt"].split("\n", 1)[1].split("\n\nTwo worked examples:", 1)[0]
    text = SHEET_HEAD.replace("{n}", str(len(items))).replace("{rule}", rule)
    text += "\n".join(block(f"### Example {i}", e["statement"], e["subject"], e["evidence"], e["verdict"], e["reason"])
                      for i, e in enumerate(design["examples"], 1))
    other_cases = design["prompt"].split("\n\nNow the statement to check.", 1)[0].rsplit("\n\n", 1)[-1]
    text += f"\n{other_cases}\n\n---\n\n"
    text += "\n---\n\n".join(block(f"## {i}", c["statement"], c["subjectShown"], c["evidenceShown"]) for i, c in enumerate(items, 1))
    out = Path(args.out)
    key = [{"item": i, "id": c["id"], "database": c["database"], "basis": c["basis"], "modelVerdict": c["verdict"]}
           for i, c in enumerate(items, 1)]
    key_path = WORK / args.name / "review-key.json"
    if key_path.exists() and json.loads(key_path.read_text())["items"] != key:
        raise SystemExit("The issued review key has a different item mapping. Use a separate audit folder.")
    if out.exists() and out.read_bytes() != text.encode("utf-8"):
        raise SystemExit("The output contains different content, possibly reviewer decisions. Choose a new --out.")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    if not key_path.exists():
        key_path.write_text(json.dumps({"sheet": str(out), "shuffleSeed": args.shuffle_seed, "items": key},
                                       indent=1) + "\n")
    print(f"{out}: {len(items)} statements; key in {WORK / args.name / 'review-key.json'}")
    return 0


SPELLINGS = (("correct", "correct"), ("partl", "partly"), ("wrong", "wrong"), ("unverif", "unverifiable"))


def decision_of(text: str) -> str | None:
    """A reviewer's decision word, read leniently: case, punctuation and endings such as
    "unverifiably" do not matter. None if the field is empty or names no verdict."""
    word = re.sub(r"[^a-z]", "", (text.strip().split() or [""])[0].lower())
    return next((verdict for prefix, verdict in SPELLINGS if word.startswith(prefix)), None) if word else None


def read_review(path: Path, items: list[dict[str, Any]], statements: dict[str, str]) -> dict[int, str]:
    """item number -> decision from one returned sheet; every numbered item must carry the statement of
    the key and a readable decision."""
    text = path.read_text(encoding="utf-8")
    parts = re.split(r"^## (\d+)\n", text, flags=re.M)
    found = {int(parts[i]): parts[i + 1] for i in range(1, len(parts) - 1, 2)}
    if sorted(found) != [x["item"] for x in items]:
        raise SystemExit(f"{path}: items {sorted(found)[:3]}... do not match the review key ({len(items)} items)")
    out, problems = {}, []
    for x in items:
        body = found[x["item"]]
        statement = re.search(r"^\*\*Statement:\*\* (.*?)\n\n\*\*About:\*\*", body, re.S | re.M)
        if not statement or statement.group(1).strip() != statements[x["id"]].strip():
            problems.append(f"item {x['item']}: statement differs from the key")
            continue
        decision = re.search(r"^\*\*Decision:\*\*(.*)$", body, re.M)
        verdict = decision_of(decision.group(1)) if decision else None
        if verdict is None:
            problems.append(f"item {x['item']}: no readable decision")
        else:
            out[x["item"]] = verdict
    if problems:
        raise SystemExit(f"{path}: " + "; ".join(problems[:10]))
    return out


def kappa(a: list[str], b: list[str], categories: tuple[str, ...]) -> dict[str, Any]:
    """Raw agreement and Cohen's kappa of two raters over the same items."""
    n = len(a)
    observed = sum(x == y for x, y in zip(a, b)) / n
    expected = sum((a.count(c) / n) * (b.count(c) / n) for c in categories)
    return {"n": n, "agreement": round(observed, 4),
            "kappa": round((observed - expected) / (1 - expected), 4) if expected < 1 else None}


Z95 = 1.959963984540054


def wilson(k: int, n: int, z: float = Z95) -> list[float]:
    """Wilson score interval for k successes in n trials."""
    p = k / n
    centre = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z / (1 + z * z / n) * (p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5
    return [round(max(0.0, centre - half), 4), round(min(1.0, centre + half), 4)]


def share(verdicts: list[str], verdict: str) -> dict[str, Any]:
    k, n = sum(v == verdict for v in verdicts), len(verdicts)
    return {"k": k, "n": n, "share": round(k / n, 4), "wilson95": wilson(k, n)}


def bootstrap_kappa(a: list[str], b: list[str], categories: tuple[str, ...], resamples: int, seed: int) -> list[float]:
    """Percentile 95 % interval of Cohen's kappa over items resampled with replacement. Resamples in
    which kappa is undefined (both raters use one category only) are left out."""
    rng = random.Random(seed)
    n = len(a)
    values = []
    for _ in range(resamples):
        s = [rng.randrange(n) for _ in range(n)]
        k = kappa([a[i] for i in s], [b[i] for i in s], categories)["kappa"]
        if k is not None:
            values.append(k)
    values.sort()
    return [values[int(0.025 * len(values))], values[int(0.975 * len(values)) - 1]]


def labels(bundle_dir: Path, ids: list[str]) -> dict[str, dict[str, str]]:
    """claim id -> lifecycle and extraction method, read from the bundle graphs."""
    wanted, out = set(ids), {}
    for path in sorted(bundle_dir.glob("*/graph/context.ttl")):
        g = rdflib.Graph()
        g.parse(path)
        for c in wanted - set(out):
            s = rdflib.URIRef(c)
            if (s, rdflib.RDF.type, K.Claim) in g:
                out[c] = {"lifecycle": str(g.value(s, K.lifecycle)), "extractionMethod": str(g.value(s, K.extractionMethod))}
    missing = wanted - set(out)
    if missing:
        raise SystemExit(f"{len(missing)} sampled statements not found in {bundle_dir}, e.g. {sorted(missing)[0]}")
    return out


def agreement(args: argparse.Namespace) -> int:
    """Agreement of the returned review sheets with each other and with the model judge, verdict shares
    with Wilson intervals by evidence basis, lifecycle and extraction method, and bootstrap intervals
    of the kappas."""
    folder = Path(args.dir) if args.dir else WORK / args.name
    items = json.loads((folder / "review-key.json").read_text())["items"]
    statements = {r["id"]: r["statement"] for r in json.loads((folder / "verdicts.json").read_text())}
    paths = [Path(p) for p in args.reviews] if args.reviews else sorted((folder / "reviews").glob("review_*.md"))
    if len(paths) < 1:
        raise SystemExit(f"no returned sheets: pass --reviews or put review_<n>.md under {folder / 'reviews'}")
    raters = {"model": [x["modelVerdict"] for x in items]}
    for path in paths:
        decisions = read_review(path, items, statements)
        raters[path.stem] = [decisions[x["item"]] for x in items]
    binary = lambda v: [("supported" if x in ("correct", "partly") else "not supported") for x in v]  # noqa: E731
    names = list(raters)
    pairs = {}
    for i, p in enumerate(names):
        for q in names[i + 1:]:
            verdicts = kappa(raters[p], raters[q], VERDICTS)
            verdicts["bootstrap95"] = bootstrap_kappa(raters[p], raters[q], VERDICTS, args.resamples, args.seed)
            pairs[f"{p} vs {q}"] = {"verdicts": verdicts, "correctOrPartly": kappa(
                binary(raters[p]), binary(raters[q]), ("supported", "not supported"))}
    counts = {name: {basis: {v: sum(r == v for r, x in zip(rs, items) if x["basis"] == basis) for v in VERDICTS}
                     for basis in BASES} for name, rs in raters.items()}
    design = folder / "design.json"
    split = args.split or (json.loads(design.read_text())["split"] if design.exists() else "bird-mini-dev-sqlite")
    label = labels(Path(args.bundle_dir) / split, [x["id"] for x in items])
    groups = {"basis": [x["basis"] for x in items],
              "lifecycle": [label[x["id"]]["lifecycle"] for x in items],
              "extractionMethod": [label[x["id"]]["extractionMethod"] for x in items]}
    shares = {name: {by: {g: {v: share([r for r, h in zip(rs, keys) if h == g], v) for v in ("correct", "wrong")}
                          for g in sorted(set(keys))} for by, keys in groups.items()} for name, rs in raters.items()}
    model_wrong = [i for i, v in enumerate(raters["model"]) if v == "wrong"]
    overlap = {"modelWrong": len(model_wrong)}
    overlap.update({name: sum(raters[name][i] == "wrong" for i in model_wrong) for name in names[1:]})
    overlap["allReviewers"] = sum(all(raters[name][i] == "wrong" for name in names[1:]) for i in model_wrong)
    result = {"items": len(items), "sheets": [p.name for p in paths], "split": split, "categories": list(VERDICTS),
              "correctOrPartly": "correct and partly against wrong and unverifiable",
              "bootstrap": {"resamples": args.resamples, "seed": args.seed, "interval": "2.5th and 97.5th percentile"},
              "counts": counts, "shares": shares, "wrongOverlap": overlap, "pairs": pairs}
    (folder / "agreement.json").write_text(json.dumps(result, indent=1) + "\n")
    print("| Raters | Items | Agreement | Kappa | Bootstrap 95 % CI | Kappa, correct or partly |\n|---|---:|---:|---:|---|---:|")
    for pair, r in pairs.items():
        v, b = r["verdicts"], r["correctOrPartly"]
        lo, hi = v["bootstrap95"]
        print(f"| {pair} | {v['n']} | {100 * v['agreement']:.1f} % | {v['kappa']:.2f} | {lo:.2f} to {hi:.2f} | {b['kappa']:.2f} |")
    print("\n| Rater | Group | Items | Correct | Wilson 95 % CI |\n|---|---|---:|---:|---|")
    for name, by in shares.items():
        for kind, gs in by.items():
            for g, s in gs.items():
                c = s["correct"]
                print(f"| {name} | {kind} {g} | {c['n']} | {c['k']} ({100 * c['share']:.1f} %) | "
                      f"{100 * c['wilson95'][0]:.1f} to {100 * c['wilson95'][1]:.1f} % |")
    print(f"\nwrong overlap: {overlap}\nwritten to {folder / 'agreement.json'}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    r = sub.add_parser("run")
    r.add_argument("--split", default="bird-mini-dev-sqlite")
    r.add_argument("--name", default="bird-mini-dev-sqlite", help="folder under work/statement-audit/")
    r.add_argument("--per-basis", type=int, default=60)
    r.add_argument("--seed", type=int, default=0)
    r.add_argument("--model", default="claude-opus-5-5")
    s = sub.add_parser("summary")
    s.add_argument("--name", default="bird-mini-dev-sqlite")
    h = sub.add_parser("sheet")
    h.add_argument("--name", default="bird-mini-dev-sqlite")
    h.add_argument("--out", required=True)
    h.add_argument("--shuffle-seed", type=int, default=20261125)
    a = sub.add_parser("agreement")
    a.add_argument("--name", default="bird-mini-dev-sqlite")
    a.add_argument("--dir", help="audit folder with review-key.json, verdicts.json and reviews/ (default work/statement-audit/<name>)")
    a.add_argument("--reviews", nargs="*", help="returned sheets (default <dir>/reviews/review_*.md)")
    a.add_argument("--split", help="bundle split of the sample (default: from design.json)")
    a.add_argument("--bundle-dir", default=str(BUNDLE_DIR), help="folder of the bundle splits")
    a.add_argument("--resamples", type=int, default=10000, help="bootstrap resamples of the kappa intervals")
    a.add_argument("--seed", type=int, default=0, help="bootstrap seed")
    args = parser.parse_args(argv)
    return {"run": run, "summary": summary, "sheet": sheet, "agreement": agreement}[args.command](args)


if __name__ == "__main__":
    sys.exit(main())
