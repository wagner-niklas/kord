"""Sources state: documented descriptions as verbatim passages (no model calls).

BIRD: <db>/database_description/<table>.csv with original_column_name, column_name,
column_description, data_format, value_description.

Descriptions that do not ship next to the database file (BIRD Mini-Dev: its own complete
package, read by init.sh) come with database_description/PROVENANCE.json: source archive
and path, file hashes and the target snapshot. Without it the descriptions belong to the
database they ship with.
"""
from __future__ import annotations

import codecs
import csv
import hashlib
import io
import json
import re
from pathlib import Path
from typing import Any

from pipeline.engines import active
from pipeline.access import AccessGuard
from pipeline.config import sha256_text

FORMULA_HINT = re.compile(r"(\w[\w ()%.-]*[=:]\s*[\w ()%.-]+\s*(/|\bx\b|\*|\+|-)\s*[\w(])|normal range|"
                          r"[<>]=?\s*-?\d|\bbetween\s+-?\d|\d+\s*-\s*\d+\s*:|more than \d|less than \d", re.I)


def slug(text: str) -> str:
    s = re.sub(r"[^A-Za-z0-9]+", "-", text.strip()).strip("-").lower()
    return s or "x"


def tokens(text: str) -> set[str]:
    parts = re.sub(r"([a-z])([A-Z])", r"\1 \2", text)
    return {t for t in re.split(r"[^A-Za-z0-9]+", parts.lower()) if t}


def letters(text: str) -> str:
    """The letters and digits of a name, lower-case: `UserId`, `userid` and "User Id" agree. A
    server may fold the case of its column names (PostgreSQL: `userid`), so word boundaries
    taken from the case alone would differ between the dialects of one database."""
    return re.sub(r"[^0-9a-z]+", "", text.lower())


def trivial_description(description: str, column: str, expanded: str) -> bool:
    d = tokens(description)
    return (not d or d <= tokens(column) or bool(expanded and d <= tokens(expanded))
            or letters(description) == letters(column))


def alias_adds_word(column: str, expanded: str) -> bool:
    """BIRD's expanded column name is an alias only if it adds a word (docs/METHOD.md §5);
    "User Id" adds none to `userid`, whatever the case of the column name."""
    return bool(expanded) and bool(tokens(expanded) - tokens(column)) and letters(expanded) != letters(column)


def unique_id(base: str, used: set[str]) -> str:
    candidate, n = base, 2
    while candidate in used:
        candidate, n = f"{base}-{n}", n + 1
    used.add(candidate)
    return candidate


def _cp1252_undefined_as_latin1(err: UnicodeDecodeError) -> tuple[str, int]:
    return err.object[err.start:err.end].decode("latin-1"), err.end


codecs.register_error("cp1252-latin1", _cp1252_undefined_as_latin1)

# C1 control characters (U+0080-U+009F) in decoded text are Windows-1252 bytes that an
# earlier conversion read as Latin-1, as in BIRD's codebooks (U+0095 for a bullet). They are
# mapped back to the Windows-1252 characters; undefined positions stay as they are.
_C1_TO_CP1252 = {}
for _byte in range(0x80, 0xA0):
    try:
        _C1_TO_CP1252[_byte] = bytes([_byte]).decode("cp1252")
    except UnicodeDecodeError:
        pass


def _decode(data: bytes) -> str:
    """Text of a source file with line endings normalised to LF (a CR inside a quoted CSV
    field would otherwise survive in the header but not in the re-read Markdown body).
    Files that are not UTF-8 are read as Windows-1252, the encoding of BIRD's codebooks,
    so its list bullet 0x95 becomes "•" and not an invisible control character; the five
    bytes Windows-1252 leaves undefined keep their Latin-1 meaning. C1 control characters
    left by an earlier wrong conversion are repaired the same way."""
    try:
        text = data.decode("utf-8-sig")
    except UnicodeDecodeError:
        text = data.decode("cp1252", errors="cp1252-latin1")
    return text.translate(_C1_TO_CP1252).replace("\r\n", "\n").replace("\r", "\n")


def _passage(pid: str, text: str, locator: str, source_version: str, kind: str) -> dict[str, Any]:
    return {"id": pid, "text": text, "locator": locator, "sourceVersion": source_version,
            "passageSha256": sha256_text(text), "textKind": kind}


PROVENANCE_FILE = "PROVENANCE.json"
PROVENANCE_FORMAT = "kord/description-provenance/2"


def bird_sources(guard: AccessGuard, db_dir: Path, struct: dict[str, Any],
                 spelling: dict[str, str] | None = None) -> dict[str, Any]:
    """BIRD's description files as passages and per-column facts. `spelling` (original_schema)
    gives a server's names as the SQLite file spells them; the words of a column name are read
    from that spelling, so that a server which folds names (PostgreSQL: `userid`) judges
    descriptions and aliases as the SQLite build does (`UserId`)."""
    spelling = spelling or {}
    tables = {t["name"].lower(): t for t in struct["tables"]}
    desc_dir = db_dir / "database_description"
    out: dict[str, Any] = {"passages": [], "columns": {}, "files": []}
    used: set[str] = set()
    if not desc_dir.is_dir():
        out["note"] = "no database_description directory"
        return out
    if (desc_dir / PROVENANCE_FILE).is_file():
        provenance = json.loads(_decode(guard.read_bytes(desc_dir / PROVENANCE_FILE)))
        if provenance.get("format") != PROVENANCE_FORMAT:
            raise ValueError(f"unknown description provenance format {provenance.get('format')!r}")
        out["provenance"] = provenance
    for path in guard.listdir(desc_dir):
        if path.suffix.lower() != ".csv":
            continue
        raw = guard.read_bytes(path)
        file_sha = hashlib.sha256(raw).hexdigest()
        out["files"].append({"file": path.name, "sha256": file_sha})
        table = tables.get(path.stem.lower())
        if table is None:
            out.setdefault("unmatchedFiles", []).append(path.name)
            continue
        reader = csv.DictReader(io.StringIO(_decode(raw)))
        reader.fieldnames = [(f or "").strip().lower() for f in (reader.fieldnames or [])]
        columns = {c["name"].lower(): c["name"] for c in table["columns"]}
        names = reader.fieldnames
        # unnamed columns after value_description, and fields beyond the header; an unnamed
        # first column is a row index (codebase_comments Solution.csv)
        spill = {None} | ({""} if "value_description" in names
                          and "" in names[names.index("value_description") + 1:] else set())
        for row_no, row in enumerate(reader, start=2):
            get = lambda key: (row.get(key) or "").strip()  # noqa: E731
            # a row with one comma too many puts its value description into a column without
            # a header name (financial account.csv, the `POPLATEK MESICNE` codes of frequency)
            overflow = [str(v).strip() for k, vs in row.items() if k in spill
                        for v in (vs if isinstance(vs, list) else [vs]) if v and str(v).strip()]
            if overflow:
                row["value_description"] = "\n".join([get("value_description")] * bool(get("value_description"))
                                                     + overflow)
            original = get("original_column_name")
            column = columns.get(original.lower())
            if column is None:
                out.setdefault("unmatchedColumns", []).append(f"{path.name}:{original}")
                continue
            fields = [("column", original), ("expanded name", get("column_name")),
                      ("description", get("column_description")), ("data format", get("data_format")),
                      ("value description", get("value_description"))]
            text = "\n".join(f"{label}: {value}" for label, value in fields if value)
            pid = unique_id(f"references/database-description#{slug(table['name'])}-{slug(column)}", used)
            out["passages"].append(_passage(pid, text, f"database_description/{path.name}#row={row_no}",
                                            file_sha, "csv-row-fields"))
            description = get("column_description")
            expanded = get("column_name")
            spelled = spelling.get(f"{table['name']}.{column}".lower(), column)
            out["columns"][f"{table['name']}.{column}"] = {
                "table": table["name"], "column": column, "passage": pid,
                "description": description, "expandedName": expanded,
                "valueDescription": get("value_description"), "dataFormat": get("data_format"),
                "trivial": trivial_description(description, spelled, expanded),
                "alias": expanded if alias_adds_word(spelled, expanded) else None,
                "formulaHint": bool(FORMULA_HINT.search(get("value_description") + " " + description)),
            }
    return out


def provenance_problems(src: dict[str, Any], snapshot_sha: str) -> list[str]:
    """The manifest must name exactly the description files read and this snapshot."""
    provenance = src.get("provenance")
    if not provenance:
        return []
    problems = []
    read = {f["file"]: f["sha256"] for f in src.get("files", [])}
    if provenance.get("files") != read:
        problems.append("description files differ from PROVENANCE.json")
    if (provenance.get("target") or {}).get("snapshotSha256") != snapshot_sha:
        problems.append("PROVENANCE.json names another target snapshot")
    return problems


def original_schema(db_path: Path, sha: str, struct: dict[str, Any], table_slugs: dict[str, str]) -> dict[str, Any]:
    """The schema of the database's original SQLite file, for a build on a server. BIRD made its
    MySQL and PostgreSQL dumps from these files and left out foreign keys that the data violates
    or the target lacks a key for (european_football_2 declares 31 in SQLite, 26 in PostgreSQL,
    5 in MySQL). Returns the CREATE TABLE passages of the tables the server has and the
    original foreign keys in the server's names (matched without regard to case), and the
    original spelling of the server's table and column names (`spelling`, keys in lower case:
    `table` and `table.column`)."""
    from pipeline import engines
    with engines.activate(engines.SQLITE):
        twin = engines.SQLiteEngine(db_path)
        try:
            original = twin.structure()
        finally:
            twin.close()
    tables = {t["name"].lower(): t for t in struct["tables"]}
    passages, foreign_keys, spelling = [], [], {}
    for t in original["tables"]:
        server = tables.get(t["name"].lower())
        if server is None:
            continue
        # names as the SQLite file spells them, keyed by the server's names in lower case
        spelling[server["name"].lower()] = t["name"]
        for c in t["columns"]:
            spelling[f"{server['name']}.{c['name']}".lower()] = c["name"]
        if not t["ddl"]:
            continue
        pid = f"references/original-schema#{table_slugs[server['name']]}"
        passages.append(_passage(pid, t["ddl"], f"sqlite_master#{t['name']}", sha, "verbatim-ddl"))
        columns = {c["name"].lower(): c["name"] for c in server["columns"]}
        for fk in t["foreignKeys"]:
            target = tables.get(fk["targetTable"].lower()) if fk.get("targetResolved") else None
            if target is None:
                continue
            target_columns = {c["name"].lower(): c["name"] for c in target["columns"]}
            source = [columns.get(c.lower()) for c in fk["sourceColumns"]]
            referenced = [target_columns.get((c or "").lower()) for c in fk["targetColumns"]]
            if not referenced or None in source or None in referenced:
                continue
            foreign_keys.append({"sourceTable": server["name"], "targetTable": target["name"],
                                 "sourceColumns": source, "targetColumns": referenced, "passage": pid})
    return {"file": db_path.name, "sha256": sha, "passages": passages, "foreignKeys": foreign_keys,
            "spelling": spelling}


def original_keys(db_path: Path, struct: dict[str, Any], holds: Any) -> list[dict[str, Any]]:
    """Primary and unique keys of the original SQLite file that the server's catalog lacks
    (BIRD's PostgreSQL dump declares no primary key for california_schools' `schools` and no
    unique key for card_games' `cards.uuid`), in the server's names. `holds(table, columns,
    primary)` checks the key on the server's data: no duplicate, and for a primary key no NULL.
    Adds each key that holds to `struct` and returns what it added."""
    from pipeline import engines
    with engines.activate(engines.SQLITE):
        twin = engines.SQLiteEngine(db_path)
        try:
            original = {t["name"].lower(): t for t in twin.structure()["tables"]}
        finally:
            twin.close()
    added = []
    for t in struct["tables"]:
        o = original.get(t["name"].lower())
        if o is None:
            continue
        names = {c["name"].lower(): c["name"] for c in t["columns"]}

        def mapped(key: list[str]) -> list[str] | None:
            cols = [names.get(c.lower()) for c in key]
            return None if not cols or None in cols else cols
        have = [sorted(c.lower() for c in k) for k in [t["primaryKey"], *t.get("uniqueKeys", [])] if k]
        pk = mapped(o["primaryKey"]) if o["primaryKey"] and not t["primaryKey"] else None
        if pk and holds(t["name"], pk, True):
            # also where the server declares the key only as UNIQUE (PostgreSQL: frpm.cdscode),
            # which leaves its column nullable
            same = [k for k in t.get("uniqueKeys", []) if sorted(c.lower() for c in k) == sorted(c.lower() for c in pk)]
            t["uniqueKeys"] = [k for k in t.get("uniqueKeys", []) if k not in same]
            t["primaryKey"] = pk
            for c in t["columns"]:
                if c["name"] in pk:
                    c["pkPosition"] = pk.index(c["name"]) + 1
                    c["provenNotNull"] = True    # checked: the data have no NULL there
            if sorted(c.lower() for c in pk) not in have:
                have.append(sorted(c.lower() for c in pk))
            added.append({"table": t["name"], "kind": "primaryKey", "columns": pk,
                          **({"declaredByServerAs": "unique key"} if same else {})})
        for key in o.get("uniqueKeys", []):
            cols = mapped(key)
            if cols and sorted(c.lower() for c in cols) not in have and holds(t["name"], cols, False):
                t.setdefault("uniqueKeys", []).append(cols)
                have.append(sorted(c.lower() for c in cols))
                added.append({"table": t["name"], "kind": "uniqueKey", "columns": cols})
        if any(a["table"] == t["name"] for a in added):
            t["originalKeys"] = [a for a in added if a["table"] == t["name"]]
    return added


def ddl_passages(struct: dict[str, Any], snapshot_sha: str, table_slugs: dict[str, str]) -> list[dict[str, Any]]:
    return [_passage(f"references/database-schema#{table_slugs[t['name']]}", t["ddl"], active().catalog_locator(t['name']),
                     snapshot_sha, "verbatim-ddl") for t in struct["tables"] if t["ddl"]]
