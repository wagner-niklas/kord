"""Run configuration, `.env.local` loading and the freeze gate (LoadRun, FreezeGate)."""
from __future__ import annotations

import hashlib
import json
import re
import os
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
PROFILE_DIR = ROOT / "bundles" / "profiles" / "kord"
PROMPT_DIR = ROOT / "prompts"
# run outputs, caches and reports; KORD_WORK_DIR moves them (a replay checked apart from them)
WORK_DIR = Path(os.environ["KORD_WORK_DIR"]).resolve() if os.environ.get("KORD_WORK_DIR") else ROOT / "work"
BUNDLE_DIR = ROOT / "bundles"
FREEZE_DIR = ROOT / "freeze"
BASE_IRI = "https://w3id.org/kord/bundle/"
MODEL_CACHE_VERSION = 2

# Benchmark name -> where its databases live and whether it is evaluation data.
# Only BIRD train may be built without a freeze manifest (docs/METHOD.md §11).
BENCHMARKS: dict[str, dict[str, Any]] = {
    # the 9 BIRD train databases of the development questions: a subset of BIRD train, not the split
    "bird-train-subset": {"env": "SSQ_BIRD_TRAIN_DB_DIR", "evaluation": False},
    "bird-dev": {"env": "SSQ_BIRD_DEV_DB_DIR", "evaluation": True},
    "bird-mini-dev-sqlite": {"env": "SSQ_BIRD_MINIDEV_SQLITE_DIR", "evaluation": True},
    # The server dialects (scripts/dialect_servers.sh). The data are read from the server; the
    # directory still gives the databases and their description files. BIRD train databases are
    # copied into one namespace each (scripts/sqlite_to_server.py); Mini-Dev keeps BIRD's dumps,
    # in which all 11 databases share one namespace.
    "bird-train-subset-mysql": {"env": "SSQ_BIRD_TRAIN_DB_DIR", "evaluation": False, "dialect": "mysql"},
    "bird-train-subset-postgresql": {"env": "SSQ_BIRD_TRAIN_DB_DIR", "evaluation": False, "dialect": "postgresql"},
    "bird-mini-dev-mysql": {"env": "SSQ_BIRD_MINIDEV_SQLITE_DIR", "evaluation": True, "dialect": "mysql",
                            "namespace": "BIRD"},
    "bird-mini-dev-postgresql": {"env": "SSQ_BIRD_MINIDEV_SQLITE_DIR", "evaluation": True,
                                 "dialect": "postgresql", "namespace": "public"},
    # BIRD's hidden test split, run by BIRD on its own machines: test_databases/ is laid out
    # like dev_databases/; its questions (test.json) carry no question_id and an empty SQL.
    "bird-test": {"env": "SSQ_BIRD_TEST_DB_DIR", "evaluation": True},
}


class ConfigError(Exception):
    pass


def load_env_file(path: Path) -> dict[str, str]:
    """Reads KEY=VALUE lines. Values are never logged by this module."""
    values: dict[str, str] = {}
    if not path.exists():
        return values
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        if key.startswith("export "):
            key = key[len("export "):].strip()
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        else:  # unquoted: " # ..." starts a comment
            value = re.split(r"\s+#", value, maxsplit=1)[0].strip()
        values[key] = value
    return values


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


OS_METADATA = {".DS_Store", "Thumbs.db", "desktop.ini"}


def is_os_metadata(path: Path) -> bool:
    """A file the operating system writes into a folder (Finder, Explorer); never content."""
    return path.name in OS_METADATA or path.name.startswith("._")


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def stable_json(value: Any) -> str:
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"), default=str)


@dataclass
class LookupPolicy:
    id: str
    label: str
    description: str
    allowSourceNulls: bool
    requireNonNullTarget: bool
    minimumCoverage: str  # decimal lexical form, e.g. "0.95"
    minimumNonNullRows: int
    minimumDistinctKeys: int
    version: str = "1"


DEFAULT_POLICIES = [
    LookupPolicy(
        id="policies/pipeline-required-lookup-v1",
        label="Pipeline required lookup policy",
        description=("Uncalibrated development default, version 1, that disallows source and target NULL keys "
                     "and requires 100% row and distinct-key coverage of non-NULL source keys, unique non-NULL "
                     "target values, at least three non-NULL source rows and two distinct source keys."),
        allowSourceNulls=False, requireNonNullTarget=True, minimumCoverage="1.0",
        minimumNonNullRows=3, minimumDistinctKeys=2),
    LookupPolicy(
        id="policies/pipeline-optional-lookup-v1",
        label="Pipeline optional lookup policy",
        description=("Uncalibrated development default, version 1, that allows source and target NULL keys "
                     "and requires at least 95% row and distinct-key coverage of non-NULL source keys (tolerated "
                     "orphans remain recorded), unique non-NULL target values, at least three non-NULL source "
                     "rows and two distinct source keys."),
        allowSourceNulls=True, requireNonNullTarget=False, minimumCoverage="0.95",
        minimumNonNullRows=3, minimumDistinctKeys=2),
]


@dataclass
class Budget:
    # Sized on the largest BIRD databases: a wide database needs roughly 450k-700k tokens with
    # its critic and repairs. Usage counts on across resumes of the same run and
    # database, so a database that once hits its limit stays stuck until the limit is raised;
    # the limits keep about twice the largest expected need. The endpoint's daily request quota
    # is a separate limit and stops the run on its own (QuotaExhausted).
    max_calls_run: int = 3000
    max_tokens_run: int = 10_000_000
    max_seconds_run: int = 12 * 3600
    max_calls_db: int = 500
    max_tokens_db: int = 1_500_000
    max_output_tokens: int = 16_384      # output allowance per call, reserved before sending; long
                                         # concept and code-list answers need more than 4096


@dataclass
class Limits:
    full_count_row_limit: int = 2_000_000   # above: sampled source-side measurements
    sample_every_k_min: int = 2
    sample_target_rows: int = 200_000
    query_seconds: float = 120.0            # per SQL statement; exceeded -> inconclusive
    top_values: int = 10
    # published frequent values (docs/METHOD.md §7): the full list up to top_values distinct values,
    # the top_values most frequent ones when they cover this share of the non-NULL rows, otherwise
    # a few most frequent values of a text column and nothing for numbers, dates and unique columns
    frequent_min_coverage: float = 0.5
    frequent_max_distinct_share: float = 0.9   # above: nearly every value occurs once, nothing is listed
    frequent_text_examples: int = 3
    frequent_min_top_count: int = 10        # below: even the most frequent value is rare, nothing is listed
    frequent_value_chars: int = 80          # longer values are free text and are not listed
    sample_rows: int = 5
    value_chars: int = 80                   # truncation of values sent to the model
    dictionary_values: int = 50
    dictionary_columns_per_call: int = 8    # Dictionaries asks per table, at most this many columns at once
    measure_columns_per_call: int = 12      # Measures asks per table, at most this many columns at once
    # foreign key discovery: SPIDER partial INDs and HoPF (docs/METHOD.md §6)
    ind_max_violation_share: float = 0.05   # SPIDER §6 experiment: 5 % of distinct dependent values
    ind_max_distinct: int = 2_000_000       # columns with more distinct values are not tested (logged)
    ind_seconds: float = 600.0              # whole discovery; columns not read in time are logged
    hopf_value_length_n: int = 8            # HoPF §4.1 value length penalty
    hopf_buckets: int = 20                  # HoPF §4.2 histogram buckets
    hopf_max_pk_combinations: int = 1024    # enumeration cap; widest candidate lists are cut first
    max_join_measurements: int = 400
    join_measure_seconds: float = 900.0     # whole JoinMeasure state; the rest is logged as not measured
    max_repair_attempts: int = 2
    # chunk_chars controls grouping. max_context_chars bounds the rendered user message,
    # including repair feedback and the previous answer. The system prompt is separate;
    # character counts do not establish the configured model's token context window.
    chunk_chars: int = 60_000
    max_context_chars: int = 200_000


@dataclass
class RunConfig:
    run_id: str
    benchmark: str
    databases: list[str] | None
    limit: int | None
    llm_mode: str                      # live | replay | fake | dry-run | off
    model: str
    base_url: str
    deterministic_only: bool
    freeze_manifest: str | None
    budget: Budget = field(default_factory=Budget)
    limits: Limits = field(default_factory=Limits)
    policies: list[LookupPolicy] = field(default_factory=lambda: list(DEFAULT_POLICIES))
    db_dir: str = ""
    dialect: str = "sqlite"            # sqlite | mysql | postgresql: the engine the data are read from
    namespace: str = ""                # server namespace shared by all databases; empty: one per database
    # where validated bundles are written; links inside a bundle are always computed for their
    # place under bundles/, so a staged set can be moved there unchanged (not part of the method)
    publish_root: str = ""
    # a server dialect build takes the model answers of the SQLite build of the same databases
    # (the run id of that build): what a database means does not depend on the dialect, so all
    # dialects of one database carry the same documented semantics (llm_states._ask)
    twin_run: str = ""

    # never serialised
    api_key: str = field(default="", repr=False)
    server_url: str = field(default="", repr=False)    # carries the reader's password

    @property
    def work_dir(self) -> Path:
        return WORK_DIR / self.run_id


    @property
    def output_dir(self) -> Path:
        """Live and deterministic-only builds publish under bundles/. Fake and dry-run builds
        are test output and replays are checks of the published set; both stay under work/, so
        they never overwrite a bundle."""
        if self.llm_mode == "live" or self.deterministic_only or self.llm_mode == "off":
            return BUNDLE_DIR / self.benchmark
        return self.work_dir / "bundles" / self.benchmark

    @property
    def publish_dir(self) -> Path:
        """Where `_publish` writes: output_dir, or the same split under --publish-root."""
        return Path(self.publish_root) / self.benchmark if self.publish_root else self.output_dir

    def manifest(self) -> dict[str, Any]:
        """Non-secret run manifest."""
        data = asdict(self)
        data.pop("api_key", None)
        data.pop("server_url", None)
        data.pop("base_url", None)
        data["endpoint"] = endpoint_identity(self.base_url)
        data["prompts"] = prompt_hashes()
        data["temperature"] = "0 where the model accepts it"
        data["code"] = code_hash()
        data["profile"] = {p.name: sha256_file(p) for p in sorted(PROFILE_DIR.glob("*")) if p.is_file()}
        data["modelRequest"] = model_request_identity(self)
        return data


def prompt_hashes() -> dict[str, str]:
    return {p.name: sha256_file(p) for p in sorted(PROMPT_DIR.glob("*.md"))}


def code_hash() -> str:
    h = hashlib.sha256()
    for path in sorted((ROOT / "pipeline").glob("*.py")):
        h.update(path.name.encode())
        h.update(path.read_bytes())
    return h.hexdigest()


def endpoint_identity(base_url: str) -> str:
    """Provider identity without credentials: scheme, host and path of the endpoint."""
    from urllib.parse import urlsplit
    parts = urlsplit(base_url or "")
    host = parts.hostname or ""
    if ":" in host:
        host = f"[{host}]"
    if parts.port is not None:
        host += f":{parts.port}"
    return f"{parts.scheme}://{host}{parts.path}".rstrip("/")


def answer_mode(cfg: Any) -> str:
    """How the model answers of a build were produced. A replay reads the answers a live build
    recorded, so its requests, cache keys and method are those of that live build."""
    return "live" if cfg.llm_mode == "replay" else cfg.llm_mode


def model_request_identity(cfg: RunConfig) -> dict[str, Any]:
    """Requested generation policy, shared by request and state caches. Endpoint fallbacks
    are recorded on each response rather than silently changing this requested policy."""
    return {"cacheVersion": MODEL_CACHE_VERSION, "endpoint": endpoint_identity(cfg.base_url),
            "model": cfg.model, "mode": answer_mode(cfg),
            "generation": {"max_tokens": cfg.budget.max_output_tokens, "temperature": 0,
                           "response_format": {"type": "json_object"},
                           "chat_template_kwargs": {"thinking": False}},
            "unsupportedParameterPolicy": "omit-temperature-json-mode-or-reasoning-switch-on-http-400"}


def method_fingerprint(cfg: RunConfig) -> str:
    """Everything that defines the build method and must not change between the train
    freeze and an evaluation build: code, prompts, profile, model and endpoint, LLM mode,
    deterministic-only switch, policies and limits."""
    m = cfg.manifest()
    frozen = {k: m[k] for k in ("model", "modelRequest", "policies", "limits", "budget", "prompts", "code", "profile",
                                "llm_mode", "deterministic_only")}
    frozen["llm_mode"] = answer_mode(cfg)     # a replay is the method of the live build it replays
    frozen["endpoint"] = endpoint_identity(cfg.base_url)
    return sha256_text(stable_json(frozen))


def freeze_gate(cfg: RunConfig) -> None:
    """Raises ConfigError if evaluation data would be built without a matching freeze."""
    if not BENCHMARKS[cfg.benchmark]["evaluation"]:
        return
    if not cfg.freeze_manifest:
        raise ConfigError(f"{cfg.benchmark} is evaluation data; pass --freeze-manifest from a frozen train run")
    path = Path(cfg.freeze_manifest)
    if not path.is_file():
        raise ConfigError(f"freeze manifest not found: {path}")
    frozen = json.loads(path.read_text(encoding="utf-8"))
    if frozen.get("methodFingerprint") != method_fingerprint(cfg):
        raise ConfigError("freeze manifest does not match the current code, prompts, profile, model or policies")


def write_freeze_manifest(cfg: RunConfig, name: str, method_only: bool = False) -> Path:
    """A train freeze names a completed train run whose recorded method equals the current
    one and whose databases all froze. --method-only writes a labelled method freeze
    without claiming any executed run."""
    fingerprint = method_fingerprint(cfg)
    origin: dict[str, Any] = {"methodOnly": True}
    if not method_only:
        run_dir = WORK_DIR / cfg.run_id
        manifest_path, report_path = run_dir / "manifest.json", run_dir / "report.json"
        if not (manifest_path.is_file() and report_path.is_file()):
            raise ConfigError(f"run {cfg.run_id} has no manifest and report under {run_dir}")
        recorded = json.loads(manifest_path.read_text(encoding="utf-8"))
        report = json.loads(report_path.read_text(encoding="utf-8"))
        if recorded.get("methodFingerprint") != fingerprint:
            raise ConfigError("the run was built with a different method than the current configuration")
        if recorded.get("benchmark") != "bird-train-subset":
            raise ConfigError("freeze manifests come from BIRD train runs")
        if not report.get("databases") or report.get("stopped") or \
                any(d.get("status") != "frozen" for d in report["databases"]):
            raise ConfigError("the run did not freeze every database")
        origin = {"methodOnly": False, "createdFromRun": cfg.run_id,
                  "runReportSha256": sha256_file(report_path), "databases": [d["database"] for d in report["databases"]]}
    FREEZE_DIR.mkdir(parents=True, exist_ok=True)
    path = FREEZE_DIR / f"{name}.json"
    m = cfg.manifest()
    payload = {"methodFingerprint": fingerprint, **origin, "llmMode": cfg.llm_mode,
               "deterministicOnly": cfg.deterministic_only, "endpoint": endpoint_identity(cfg.base_url),
               "model": m["model"], "prompts": m["prompts"], "code": m["code"], "profile": m["profile"],
               "policies": m["policies"], "limits": m["limits"], "budget": m["budget"]}
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return path


def replay_identity(freeze_manifest: str | None) -> tuple[str, str, str]:
    """(model, endpoint, no key) of the build a replay reproduces: from the given freeze, or from
    the builder freeze of the publication in bundles/ (publication.json)."""
    path = Path(freeze_manifest) if freeze_manifest else None
    if path is None:
        record = BUNDLE_DIR / "publication.json"
        if not record.is_file():
            raise ConfigError("replay needs --freeze-manifest or bundles/publication.json naming the builder freeze")
        path = Path(json.loads(record.read_text(encoding="utf-8"))["builderFreeze"])
    if not path.is_absolute():
        path = ROOT / path
    if not path.is_file():
        raise ConfigError(f"replay: builder freeze not found: {path}")
    freeze = json.loads(path.read_text(encoding="utf-8"))
    return freeze["model"], freeze["endpoint"], ""


def build_config(args: Any) -> RunConfig:
    env = load_env_file(ROOT / ".env.local")
    env.update({k: v for k, v in os.environ.items() if k.startswith(("SSQ_", "OPENAI_"))})
    if args.benchmark not in BENCHMARKS:
        raise ConfigError(f"unknown benchmark {args.benchmark}; choose one of {sorted(BENCHMARKS)}")
    spec = BENCHMARKS[args.benchmark]
    db_dir = env.get(spec["env"], "")
    if not db_dir:
        raise ConfigError(f"{spec['env']} is not set in .env.local; run init.sh first")
    db_path = Path(db_dir)
    if not db_path.is_absolute():
        db_path = ROOT / db_path
    llm_mode = args.llm
    # the builder has its own endpoint and key; the agent's are OPENAI_*_AGENT (agent/config.py)
    model = env.get("OPENAI_MODEL_BUNDLE", "")
    base_url = env.get("OPENAI_BASE_URL_BUNDLE", "")
    api_key = env.get("OPENAI_API_KEY_BUNDLE", "")
    if llm_mode == "replay":
        # model and endpoint are those of the published build (its builder freeze); no key, no call
        model, base_url, api_key = replay_identity(args.freeze_manifest)
    if llm_mode == "live" and not (model and base_url and api_key):
        raise ConfigError("live LLM mode needs OPENAI_BASE_URL_BUNDLE, OPENAI_API_KEY_BUNDLE and OPENAI_MODEL_BUNDLE in .env.local")
    cfg = RunConfig(run_id=args.run_id, benchmark=args.benchmark,
                    databases=args.db or None, limit=args.limit, llm_mode=llm_mode,
                    model=model or "unset", base_url=base_url, deterministic_only=args.deterministic_only,
                    freeze_manifest=args.freeze_manifest, db_dir=str(db_path),
                    publish_root=getattr(args, "publish_root", None) or "", api_key=api_key,
                    twin_run=getattr(args, "twin_run", None) or "",
                    dialect=spec.get("dialect", "sqlite"), namespace=spec.get("namespace", ""),
                    server_url=env.get(f"SSQ_{spec['dialect'].upper()}_URL", "") if "dialect" in spec else "")
    if args.max_repair_attempts is not None:
        cfg.limits.max_repair_attempts = args.max_repair_attempts
    if cfg.twin_run and cfg.dialect == "sqlite":
        raise ConfigError("--twin-run names the SQLite build a server dialect build takes its model answers from; "
                          "a SQLite build has no twin")
    return cfg
