"""Packs the recorded model answers of the publication in bundles/, so that anyone can rebuild
it without a model: `LLM=replay scripts/rebuild_all.sh` reads these answers and nothing else.

  .venv/bin/python scripts/package_answers.py            -> work/release/kord-model-answers-<tag>.tar.gz

Each bundle names the build run that produced it (`version` in its dataset.jsonld). Of each such
run, the archive holds the cache entries its databases read (their request traces name them),
not entries that an earlier build left in a seeded cache. A cache entry holds the full request
(prompt text, model, endpoint, generation settings) and the parsed answer. The archive is
deterministic (sorted members, fixed owner and time), carries MANIFEST.sha256 over its files and
a README, and is checked for the builder's API key before it is written (the key is not printed).
The answers quote and paraphrase BIRD's database descriptions and values: CC BY-SA 4.0, as the
bundles."""
from __future__ import annotations

import argparse
import gzip
import hashlib
import io
import json
import sys
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from pipeline.config import BUNDLE_DIR, WORK_DIR, load_env_file  # noqa: E402

CACHE = Path("llm-cache") / "v2"

README = """# KORD model answers, publication {tag}

The model answers that the builder recorded while building the bundles of publication `{tag}`
(bundles/publication.json, builder freeze `{freeze}`). With them, the bundles are rebuilt
without a model, API key or network access to a model:

```bash
mkdir -p replay-work && tar -xzf kord-model-answers-{tag}.tar.gz -C replay-work
LLM=replay TAG={tag} KORD_WORK_DIR="$PWD/replay-work" scripts/rebuild_all.sh
```

The replay runs every deterministic step again (profiling, join measurement, checks, decision,
rendering, validation) and takes each model answer from this archive; a request without an
answer here stops it. Its last stage compares every rebuilt bundle with the published one
(bundleSha256 over every file but log.md). The MySQL and PostgreSQL splits also need the
servers of scripts/dialect_servers.sh.

Each `<run>/llm-cache/v2/<key>.json` holds one request (prompt text, model, endpoint, generation
settings) and the answer as parsed JSON; `<key>` is the SHA-256 of the request. MANIFEST.sha256
lists the SHA-256 of every file. {entries} answers of {runs} build runs.

License: CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/). The answers quote and
interpret the database descriptions and values of the BIRD benchmark (CC BY-SA 4.0).
"""


def runs_of_publication(bundles: Path) -> dict[str, set[str]]:
    """Build run -> the databases whose published bundle it produced."""
    record = json.loads((bundles / "publication.json").read_text(encoding="utf-8"))
    runs: dict[str, set[str]] = {}
    for split in record["splits"]:
        for dataset in sorted((bundles / split).glob("*/dataset.jsonld")):
            run = json.loads(dataset.read_text(encoding="utf-8"))["version"]
            runs.setdefault(run, set()).add(dataset.parent.name)
    return runs


def used_entries(run_dir: Path) -> list[Path]:
    """The cache entries the databases of a run read: each request trace <prompt>-<key16>.json
    names the first 16 characters of its entry's key."""
    cache = run_dir / CACHE
    by_prefix: dict[str, list[Path]] = {}
    for entry in cache.glob("*.json"):
        by_prefix.setdefault(entry.name[:16], []).append(entry)
    used: dict[str, Path] = {}
    for trace in sorted(run_dir.glob("*/llm/*.json")):
        prefix = trace.stem.rsplit("-", 1)[-1]
        found = by_prefix.get(prefix, [])
        if len(found) != 1:
            raise SystemExit(f"{trace}: {len(found)} cache entries start with {prefix}")
        used[found[0].name] = found[0]
    return [used[k] for k in sorted(used)]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    record = json.loads((BUNDLE_DIR / "publication.json").read_text(encoding="utf-8"))
    tag = record["tag"]
    out = args.out or WORK_DIR / "release" / f"kord-model-answers-{tag}.tar.gz"
    runs = runs_of_publication(BUNDLE_DIR)
    members: dict[str, bytes] = {}
    for run in sorted(runs):
        run_dir = WORK_DIR / run
        if not run_dir.is_dir():
            raise SystemExit(f"run {run} of the publication is not under {WORK_DIR}")
        for entry in used_entries(run_dir):
            members[f"{run}/{CACHE.as_posix()}/{entry.name}"] = entry.read_bytes()
    key = load_env_file(ROOT / ".env.local").get("OPENAI_API_KEY_BUNDLE", "")
    if key and any(key.encode() in data for data in members.values()):
        raise SystemExit("an answer contains the builder's API key; nothing written")
    members["README.md"] = README.format(tag=tag, freeze=record.get("builderFreeze"), entries=len(members),
                                         runs=len(runs)).encode()
    members["MANIFEST.sha256"] = "".join(f"{hashlib.sha256(data).hexdigest()}  {name}\n"
                                         for name, data in sorted(members.items())).encode()
    epoch = int(record.get("sourceDateEpoch") or 0)
    raw = io.BytesIO()
    with tarfile.open(fileobj=raw, mode="w", format=tarfile.PAX_FORMAT) as tar:
        for name, data in sorted(members.items()):
            info = tarfile.TarInfo(name)
            info.size, info.mtime, info.mode, info.uid, info.gid, info.uname, info.gname = \
                len(data), epoch, 0o644, 0, 0, "", ""
            tar.addfile(info, io.BytesIO(data))
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "wb") as handle, gzip.GzipFile(fileobj=handle, mode="wb", mtime=epoch, filename="") as gz:
        gz.write(raw.getvalue())
    digest = hashlib.sha256(out.read_bytes()).hexdigest()
    print(f"wrote {out}: {len(members) - 2} answers of {len(runs)} runs, {out.stat().st_size} bytes, sha256 {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
