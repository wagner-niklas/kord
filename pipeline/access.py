"""Access manifest: the builder may read only a database file and its description files.

Questions, evidence, reference SQL and *_tables.json are refused even when they sit next
to the databases in the same download.
"""
from __future__ import annotations

import fnmatch
from dataclasses import dataclass, field
from pathlib import Path

DENIED_NAMES = ["*.json.gz", "dev.json", "train.json", "test.json", "*_gold.sql", "dev.sql", "train.sql",
                "*tables.json", "dev_*.json", "mini_dev_*", "*.jsonl"]


class AccessDenied(Exception):
    pass


@dataclass
class AccessGuard:
    allowed_roots: list[Path] = field(default_factory=list)
    log: list[str] = field(default_factory=list)

    def allow(self, path: Path) -> None:
        self.allowed_roots.append(path.resolve())

    def check(self, path: Path) -> Path:
        resolved = path.resolve()
        if not any(resolved == root or root in resolved.parents for root in self.allowed_roots):
            raise AccessDenied(f"outside the access manifest: {resolved}")
        if any(fnmatch.fnmatch(resolved.name, pattern) for pattern in DENIED_NAMES):
            raise AccessDenied(f"denied file: {resolved}")
        self.log.append(str(resolved))
        return resolved

    def read_bytes(self, path: Path) -> bytes:
        return self.check(path).read_bytes()

    def listdir(self, path: Path) -> list[Path]:
        self.check(path)
        return sorted(p for p in path.iterdir())

    def manifest(self) -> dict[str, list[str]]:
        return {"allowedRoots": [str(p) for p in self.allowed_roots], "filesRead": sorted(set(self.log))}
