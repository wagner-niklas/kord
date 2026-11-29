"""Binds a staged rebuild to what was tested and switches it into place, for scripts/rebuild_all.sh.

  python scripts/staged_proof.py method <llm>                      the build method's fingerprint now
  python scripts/staged_proof.py tree <directory>                  SHA-256 over every file path and content
  python scripts/staged_proof.py mark <run-dir> <staged> <split> <build-work-dir>   after a split froze
  python scripts/staged_proof.py certify <run-dir> <staged> <llm>  after the tests passed
  python scripts/staged_proof.py publish <run-dir> <staged> <to> <backup> <llm>

A split's marker records the tree of that split and the method that built it: the staged
split must hold exactly the bundles its build call froze, each byte for byte as frozen
(bundleSha256), and that call's report names the method. The test certificate is written only
if all markers name one method and it is the current one; it records that method and the
tree of the whole staged set. `publish` checks every
precondition before it moves anything: every marker matches their split now, the certificate
matches the method and the staged set now, and no backup target exists. It then moves the
published splits to the backup and the staged splits into place; if any move fails, every move
made so far is undone, so bundles/ holds either the whole old set or the whole new one.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

SPLITS = ("bird-train-subset", "bird-mini-dev-sqlite", "bird-dev", "bird-train-subset-mysql",
          "bird-train-subset-postgresql", "bird-mini-dev-mysql", "bird-mini-dev-postgresql")
# earlier names of published splits: a publication moves them to the backup with the rest, so
# bundles/ never keeps a split of an earlier set under its old name
RETIRED = ("bird-train",)
CERTIFICATE = "tests.ok"


def tree(directory: Path) -> str:
    h = hashlib.sha256()
    from pipeline.config import is_os_metadata
    for path in sorted(p for p in directory.rglob("*") if p.is_file() and not is_os_metadata(p)):
        h.update(str(path.relative_to(directory)).encode())
        h.update(b"\0")
        h.update(hashlib.sha256(path.read_bytes()).digest())
    return h.hexdigest()


def method(llm: str) -> str:
    from pipeline.cli import _parser
    from pipeline.config import build_config, method_fingerprint
    return method_fingerprint(build_config(_parser().parse_args(["list", "--benchmark", "bird-train-subset", "--llm", llm])))


def bundle_digest(bundle: Path) -> str:
    """The bundleSha256 of pipeline.build._freeze: every file but log.md, by relative path."""
    from pipeline.config import is_os_metadata, sha256_file, sha256_text, stable_json
    files = {str(p.relative_to(bundle)): sha256_file(p) for p in sorted(bundle.rglob("*"))
             if p.is_file() and p.name != "log.md" and not is_os_metadata(p)}
    return sha256_text(stable_json(files))


def mark(run_dir: Path, staged: Path, split: str, build_work: Path) -> None:
    """Raises ValueError unless the staged split is exactly what this build call froze."""
    report = json.loads((build_work / "report.json").read_text(encoding="utf-8"))
    if not report.get("methodFingerprint"):
        raise ValueError(f"{split}: the build report names no method")
    frozen = {Path(d["bundle"]).name: d["bundleSha256"] for d in report.get("databases", [])
              if d.get("status") == "frozen"}
    present = {p.name for p in (staged / split).iterdir() if p.is_dir()}
    if present != set(frozen):
        raise ValueError(f"{split}: staged bundles {sorted(present)} differ from those this build froze {sorted(frozen)}")
    changed = sorted(name for name, digest in frozen.items() if bundle_digest(staged / split / name) != digest)
    if changed:
        raise ValueError(f"{split}: bundles changed after they were frozen: {changed}")
    (run_dir / f"ok-{split}").write_text(json.dumps({"tree": tree(staged / split), "method": report["methodFingerprint"],
                                                     "run": report.get("run"), "bundles": frozen}) + "\n",
                                         encoding="utf-8")


def markers(run_dir: Path) -> dict[str, dict]:
    found = {}
    for split in SPLITS:
        path = run_dir / f"ok-{split}"
        if path.is_file():
            try:
                found[split] = json.loads(path.read_text(encoding="utf-8"))
            except json.JSONDecodeError:
                found[split] = {}
    return found


def certify(run_dir: Path, staged: Path, current_method: str) -> None:
    """Raises ValueError unless all splits were built by one method, the current one."""
    found = markers(run_dir)
    missing = [s for s in SPLITS if s not in found]
    methods = {m.get("method") for m in found.values()}
    if missing:
        raise ValueError(f"no certificate: not built: {missing}")
    if methods != {current_method}:
        raise ValueError(f"no certificate: the splits were built by {len(methods)} method(s), "
                         f"{'not' if current_method not in methods else 'besides'} the current one")
    (run_dir / CERTIFICATE).write_text(json.dumps({"method": current_method, "staged": tree(staged)}) + "\n",
                                       encoding="utf-8")


def preconditions(run_dir: Path, staged: Path, to: Path, backup: Path, current_method: str) -> list[str]:
    """Everything that must hold before the first move; an empty list means publishable."""
    problems = []
    found = markers(run_dir)
    for split in SPLITS:
        if not (staged / split).is_dir():
            problems.append(f"{split}: not staged")
        elif split not in found:
            problems.append(f"{split}: did not freeze every database")
        elif found[split].get("tree") != tree(staged / split):
            problems.append(f"{split}: changed after it was built")
        elif found[split].get("method") != current_method:
            problems.append(f"{split}: built by another method than the current one")
        if (to / split).exists() and (backup / split).exists():
            problems.append(f"{split}: backup target {backup / split} exists")
    certificate = run_dir / CERTIFICATE
    if not certificate.is_file():
        problems.append("no passed test run for this staged set")
    else:
        proof = json.loads(certificate.read_text(encoding="utf-8"))
        if proof.get("method") != current_method:
            problems.append("the tests passed for another method than the current one")
        if proof.get("staged") != tree(staged):
            problems.append("the staged set changed after the tests passed")
    return problems


PUBLICATION = "publication.json"
CATALOG = "catalog.jsonld"
BUNDLE_LICENSE = "https://creativecommons.org/licenses/by-sa/4.0/"


def catalog(staged: Path, tag: str) -> dict:
    """A DCAT catalog of every bundle of the staged set: one entry point that lists each
    dataset with its persistent IRI, version (its build run), license, profile and the
    dataset description to dereference. Built from the staged files alone."""
    from pipeline.config import BASE_IRI
    datasets = []
    for split in SPLITS:
        for description in sorted((staged / split).glob("*/dataset.jsonld")):
            data = json.loads(description.read_text(encoding="utf-8"))
            iri = f"{BASE_IRI}{split}/{description.parent.name}/"
            datasets.append({"@id": iri, "@type": "dcat:Dataset", "dcterms:title": data.get("title"),
                             "dcat:version": data.get("version"),
                             "dcterms:license": {"@id": data.get("license") or BUNDLE_LICENSE},
                             "dcterms:conformsTo": {"@id": "https://w3id.org/kord/vocab/"},
                             "dcat:distribution": {"@type": "dcat:Distribution",
                                                   "dcat:accessURL": {"@id": f"{iri}dataset.jsonld"},
                                                   "dcat:mediaType": {"@id": "https://www.iana.org/assignments/media-types/application/ld+json"}}})
    return {"@context": {"dcat": "http://www.w3.org/ns/dcat#", "dcterms": "http://purl.org/dc/terms/"},
            "@id": BASE_IRI, "@type": "dcat:Catalog",
            "dcterms:title": f"KORD bundles, publication {tag}",
            "dcterms:description": ("Per-database knowledge bundles for the BIRD Text-to-SQL benchmark: a Markdown "
                                    "wiki with YAML-LD headers and an RDF graph per database, built with the KORD "
                                    "pipeline. Derived from BIRD (CC BY-SA 4.0)."),
            "dcterms:license": {"@id": BUNDLE_LICENSE}, "dcat:version": tag,
            "dcterms:conformsTo": {"@id": "https://w3id.org/kord/vocab/"},
            "dcat:dataset": datasets}


def verify(rebuilt: Path, published: Path) -> tuple[bool, str]:
    """Whether a rebuilt set (a replay) reproduces the published one: the same bundles in every
    split, each with the bundleSha256 of the published bundle (every file but log.md, which
    records how this particular build ran)."""
    same, problems = 0, []
    for split in SPLITS:
        mine = {p.name: p for p in (rebuilt / split).iterdir() if p.is_dir()} if (rebuilt / split).is_dir() else {}
        theirs = {p.name: p for p in (published / split).iterdir() if p.is_dir()} if (published / split).is_dir() else {}
        for name in sorted(set(mine) | set(theirs)):
            if name not in mine or name not in theirs:
                problems.append(f"{split}/{name}: only in the {'published' if name in theirs else 'rebuilt'} set")
            elif bundle_digest(mine[name]) != bundle_digest(theirs[name]):
                problems.append(f"{split}/{name}: differs")
            else:
                same += 1
    if problems:
        return False, (f"not reproduced: {same} bundles identical, {len(problems)} not: "
                       + "; ".join(problems[:20]) + (" ..." if len(problems) > 20 else ""))
    return True, f"reproduced: all {same} bundles are identical to the published ones (bundleSha256)"


def publication_record(staged: Path, current_method: str, record: dict) -> dict:
    """The record of one publication: what the caller names (tag, builder freeze, time), the
    method and the splits, and an id over tag, method and the staged tree, by which a run names the
    bundles it read."""
    body = {**record, "methodFingerprint": current_method, "splits": list(SPLITS)}
    body["id"] = hashlib.sha256(json.dumps({"tag": record.get("tag"), "method": current_method,
                                            "staged": tree(staged)}, sort_keys=True).encode()).hexdigest()
    return body


def publish(run_dir: Path, staged: Path, to: Path, backup: Path, current_method: str, *,
            record: dict, rename=os.rename) -> tuple[bool, str]:
    """Moves the staged set into place, all or nothing. Every publication is named by its
    `record` (tag, builder freeze, time): publication.json is written into the staging area first
    and moved with the splits, so the record in bundles/ always belongs to the splits next to it;
    the previous record moves to the backup with the previous set, and a failed move puts both
    back."""
    problems = preconditions(run_dir, staged, to, backup, current_method)
    for name in (CATALOG, PUBLICATION):
        if (to / name).exists() and (backup / name).exists():
            problems.append(f"backup target {backup / name} exists")
    if problems:
        return False, "not published: " + "; ".join(problems)
    to.mkdir(parents=True, exist_ok=True)
    backup.mkdir(parents=True, exist_ok=True)
    items = SPLITS + (CATALOG, PUBLICATION)
    (staged / PUBLICATION).write_text(json.dumps(publication_record(staged, current_method, record), indent=1)
                                      + "\n", encoding="utf-8")
    (staged / CATALOG).write_text(json.dumps(catalog(staged, str(record.get("tag"))), indent=1, ensure_ascii=False)
                                  + "\n", encoding="utf-8")
    done: list[tuple[Path, Path]] = []
    try:
        for split in SPLITS + RETIRED + (CATALOG, PUBLICATION):
            if (to / split).exists():
                rename(to / split, backup / split)
                done.append((to / split, backup / split))
        for split in items:
            rename(staged / split, to / split)
            done.append((staged / split, to / split))
    except OSError as exc:
        failed_undo = []
        for source, target in reversed(done):
            try:
                rename(target, source)
            except OSError as undo:
                failed_undo.append(f"{target} -> {source}: {undo}")
        if not failed_undo:   # the staged set is as the tests certified it again
            for name in (CATALOG, PUBLICATION):
                if (staged / name).exists():
                    (staged / name).unlink()
        if failed_undo:
            return False, f"publish failed ({exc}) and could not be undone: {'; '.join(failed_undo)}"
        return False, f"publish failed ({exc}); every move was undone, bundles/ is unchanged"
    return True, f"published all {len(SPLITS)} splits to {to}; the previous set is in {backup}"


if __name__ == "__main__":
    command, args = sys.argv[1], sys.argv[2:]
    if command == "tree":
        target = Path(args[0])
        print(tree(target) if target.is_dir() else "missing")
    elif command == "method":
        print(method(args[0]))
    elif command in ("mark", "certify"):
        try:
            if command == "mark":
                mark(Path(args[0]), Path(args[1]), args[2], Path(args[3]))
            else:
                certify(Path(args[0]), Path(args[1]), method(args[2]))
        except ValueError as exc:
            print(exc)
            sys.exit(1)
    elif command == "verify":
        ok, message = verify(Path(args[0]), Path(args[1]))
        print(message)
        sys.exit(0 if ok else 1)
    elif command == "publish":
        import datetime as _dt
        epoch = os.environ.get("SOURCE_DATE_EPOCH", "").strip()
        record = {"tag": Path(args[0]).name.removeprefix("rebuild-"), "builderFreeze": args[5] if len(args) > 5 else None,
                  "published": _dt.datetime.now(_dt.timezone.utc).isoformat(timespec="seconds"),
                  # the build time of every bundle (render.build_time); a replay sets it again
                  "sourceDateEpoch": int(epoch) if epoch else None}
        ok, message = publish(Path(args[0]), Path(args[1]), Path(args[2]), Path(args[3]), method(args[4]),
                              record=record)
        print(message)
        sys.exit(0 if ok else 1)
    else:
        sys.exit(f"unknown command {command}")
