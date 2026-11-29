"""What each server namespace holds, and who may read which tables (scripts/dialect_servers.sh).

  .venv/bin/python scripts/server_state.py check  --engine mysql --namespace BIRD --source '<json>'
  .venv/bin/python scripts/server_state.py record --engine mysql --namespace BIRD --source '<json>'
  .venv/bin/python scripts/server_state.py grant  --engine mysql --namespace BIRD --database toxicology \\
      --descriptions external/data/bird-mini-dev/sqlite/toxicology/database_description

check exits 0 only if work/dialect-servers/state.json records this namespace as loaded from
exactly this source (the Mini-Dev archive and dump member, or a SQLite file's SHA-256) and the
namespace's content hash (pipeline/engines.ServerEngine.identity: engine, version, row count and
checksum of every table) is still the recorded one; otherwise 1, with the reason. record stores
the source and the content hash after a load. grant creates the read-only user kord_r_<database>
that may read the tables of one BIRD database and nothing else: in a namespace shared by several
databases (Mini-Dev), the tables that have a description file. Root credentials come from
work/dialect-servers/root.env, the readers' password from reader.env; nothing is printed."""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
STATE = ROOT / "work" / "dialect-servers" / "state.json"
PORTS = {"mysql": 13306, "postgresql": 15432}


def root_url(engine: str) -> str:
    if engine == "mysql":
        return f"mysql://root:{os.environ['MYSQL_ROOT_PASSWORD']}@127.0.0.1:{PORTS[engine]}"
    return f"postgresql://postgres:{os.environ['POSTGRES_PASSWORD']}@127.0.0.1:{PORTS[engine]}/BIRD"


def identity(engine: str, namespace: str) -> str:
    from pipeline.engines import ServerEngine
    server = ServerEngine(root_url(engine), namespace)
    try:
        return server.identity()
    finally:
        server.close()


def load_state() -> dict:
    return json.loads(STATE.read_text(encoding="utf-8")) if STATE.is_file() else {}


def check(engine: str, namespace: str, source: dict) -> int:
    entry = load_state().get(engine, {}).get(namespace)
    if not entry:
        print(f"{engine} {namespace}: not recorded as loaded")
        return 1
    if entry.get("source") != source:
        print(f"{engine} {namespace}: loaded from another source")
        return 1
    try:
        current = identity(engine, namespace)
    except Exception as exc:  # the namespace is missing or unreadable
        print(f"{engine} {namespace}: cannot be read ({type(exc).__name__})")
        return 1
    if current != entry.get("identity"):
        print(f"{engine} {namespace}: content differs from the recorded load")
        return 1
    return 0


def record(engine: str, namespace: str, source: dict) -> int:
    state = load_state()
    state.setdefault(engine, {})[namespace] = {
        "source": source, "identity": identity(engine, namespace),
        "recorded": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}
    STATE.write_text(json.dumps(state, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(f"{engine} {namespace}: recorded content {state[engine][namespace]['identity'][:12]}")
    return 0


def grant(engine: str, namespace: str, database: str, descriptions: Path | None) -> int:
    """kord_r_<database> may read the database's tables and nothing else."""
    password = os.environ["READER_PASSWORD"]
    from pipeline.engines import ServerEngine, reader
    user = reader(database)
    wanted = sorted(p.stem for p in descriptions.glob("*.csv")) if descriptions else None
    server = ServerEngine(root_url(engine), namespace, wanted)
    tables = server.structure()["tables"]
    names = [t["name"] for t in tables]
    cur = server.conn.cursor()
    try:
        if engine == "mysql":
            cur.execute(f"DROP USER IF EXISTS '{user}'@'%'")
            cur.execute(f"CREATE USER '{user}'@'%%' IDENTIFIED BY %s", (password,))
            for name in names:
                cur.execute(f"GRANT SELECT, SHOW VIEW ON `{namespace}`.`{name.replace('`', '``')}` TO '{user}'@'%'")
        else:
            cur.execute("SELECT 1 FROM pg_roles WHERE rolname = %s", (user,))
            if cur.fetchone():
                cur.execute(f'REASSIGN OWNED BY "{user}" TO postgres')
                cur.execute(f'DROP OWNED BY "{user}"')
                cur.execute(f'DROP ROLE "{user}"')
            from psycopg import sql
            cur.execute(sql.SQL("CREATE ROLE {} LOGIN PASSWORD {}").format(sql.Identifier(user), sql.Literal(password)))
            cur.execute(f'ALTER ROLE "{user}" SET default_transaction_read_only = on')
            cur.execute(f'ALTER ROLE "{user}" SET search_path = "{namespace}"')
            cur.execute(f'GRANT CONNECT ON DATABASE "BIRD" TO "{user}"')
            cur.execute(f'GRANT USAGE ON SCHEMA "{namespace}" TO "{user}"')
            for name in names:
                cur.execute(f'GRANT SELECT ON TABLE "{namespace}"."{name.replace(chr(34), chr(34) * 2)}" TO "{user}"')
    finally:
        cur.close()
        server.close()
    have = {n.lower() for n in names}
    missing = [w for w in wanted or [] if w.lower() not in have]
    print(f"{engine} {user}: may read {len(names)} tables of {database} in {namespace}"
          + (f"; described but not on the server: {', '.join(missing)}" if missing else ""))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("command", choices=("check", "record", "grant"))
    parser.add_argument("--engine", choices=sorted(PORTS), required=True)
    parser.add_argument("--namespace", required=True)
    parser.add_argument("--source", help="JSON: where the namespace was loaded from")
    parser.add_argument("--database", help="grant: the BIRD database")
    parser.add_argument("--descriptions", type=Path, help="grant: its description folder (shared namespace)")
    args = parser.parse_args()
    if args.command == "grant":
        return grant(args.engine, args.namespace, args.database, args.descriptions)
    source = json.loads(args.source)
    return (check if args.command == "check" else record)(args.engine, args.namespace, source)


if __name__ == "__main__":
    sys.exit(main())
