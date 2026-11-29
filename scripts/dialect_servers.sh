#!/usr/bin/env bash
# The MySQL and PostgreSQL servers behind the Mini-Dev dialects, in local Docker containers:
#
#   scripts/dialect_servers.sh          start (and on first use create and load) both servers
#   scripts/dialect_servers.sh stop     stop both containers; their volumes keep the data
#
# What it sets up, once:
# 1. MySQL 8.4 and PostgreSQL 14 (the versions of BIRD's dumps), on 127.0.0.1:13306 and :15432
#    only, with root passwords in work/dialect-servers/root.env (generated, never printed);
# 2. BIRD's Mini-Dev dumps (minidev/MINIDEV_mysql|postgresql/BIRD_dev.sql of
#    external/downloads/bird-mini-dev-0703.zip) in the database BIRD: all 11 databases share one
#    namespace there, as in BIRD's own evaluation;
# 3. the 9 BIRD train databases of the development subset, copied with
#    scripts/sqlite_to_server.py into one namespace each (MySQL database / PostgreSQL schema);
# 4. one read-only user per BIRD database, kord_r_<database>, that may read only that database's
#    tables (in Mini-Dev's shared namespace: those with a description file), plus kord_reader for
#    diagnostics; the connection URL (user kord_reader, whose name the code replaces by the
#    database's reader) in SSQ_MYSQL_URL and SSQ_POSTGRESQL_URL of .env.local.
# What each namespace was loaded from and its content hash are kept in
# work/dialect-servers/state.json; a namespace whose source or content no longer matches is
# loaded again.
#
# Exit codes: 0 ready; 1 a step failed (see the output).
set -euo pipefail
cd "$(dirname "$0")/.."
DIR=work/dialect-servers
ZIP=external/downloads/bird-mini-dev-0703.zip
TRAIN_DBS="car_retails cookbook cs_semester food_inspection_2 movielens regional_sales university superstore video_games"
MY=kord-minidev-mysql
PG=kord-minidev-postgresql
mkdir -p "$DIR"

if [ "${1:-}" = "stop" ]; then
  docker stop "$MY" "$PG" >/dev/null && echo "stopped $MY and $PG"
  exit 0
fi

umask 077
if [ ! -f "$DIR/root.env" ]; then
  { echo "MYSQL_ROOT_PASSWORD=$(openssl rand -hex 16)"; echo "POSTGRES_PASSWORD=$(openssl rand -hex 16)"; } > "$DIR/root.env"
fi
if [ ! -f "$DIR/reader.env" ]; then
  echo "READER_PASSWORD=$(openssl rand -hex 16)" > "$DIR/reader.env"
fi
set -a; . "$DIR/root.env"; . "$DIR/reader.env"; set +a
umask 022

start() {  # start <name> <docker run args...>
  local name=$1; shift
  if docker container inspect "$name" >/dev/null 2>&1; then
    docker start "$name" >/dev/null
  else
    docker run -d --name "$name" --label kord-dialect=1 "$@" >/dev/null
  fi
}
start "$MY" -p 127.0.0.1:13306:3306 -e MYSQL_ROOT_PASSWORD -v "$MY:/var/lib/mysql" mysql:8.4 \
  --skip-log-bin --innodb-flush-log-at-trx-commit=0 --innodb-buffer-pool-size=1G
start "$PG" -p 127.0.0.1:15432:5432 -e POSTGRES_PASSWORD -v "$PG:/var/lib/postgresql/data" postgres:14

my() { docker exec -i "$MY" mysql -N -uroot -p"$MYSQL_ROOT_PASSWORD" "$@" 2> >(grep -v "Using a password" >&2); }
pg() { docker exec -i "$PG" psql -tA -q -U postgres "$@"; }
for _ in $(seq 120); do
  docker exec "$MY" mysqladmin -uroot -p"$MYSQL_ROOT_PASSWORD" ping >/dev/null 2>&1 \
    && docker exec "$PG" pg_isready -U postgres >/dev/null 2>&1 && break
  sleep 2
done

# 2. Mini-Dev dumps. A namespace counts as loaded only if work/dialect-servers/state.json records
# it as loaded from this archive and dump member and its content hash (data and schema) is still
# the recorded one (scripts/server_state.py); otherwise it is loaded again from the dump, every
# statement of which must succeed, and scripts/verify_dump.py compares the rows of every table
# and the keys with the dump before the load is recorded.
ARCHIVE_SHA=$(grep -Eo '[0-9a-f]{64}' "$ZIP.sha256" | head -1)
[ -n "$ARCHIVE_SHA" ] || { echo "no checksum for $ZIP; run init.sh first" >&2; exit 1; }
state() { .venv/bin/python scripts/server_state.py "$@"; }
dump_source() {  # dump_source <member>: archive checksum, member, CRC-32 and size as JSON
  unzip -lv "$ZIP" "$1" | awk -v sha="$ARCHIVE_SHA" -v m="$1" '$NF == m {
    printf "{\"archive\": \"bird-mini-dev-0703.zip\", \"archiveSha256\": \"%s\", \"member\": \"%s\", \"crc32\": \"%s\", \"bytes\": %s}", sha, m, $7, $1 }'
}
MY_SRC=$(dump_source minidev/MINIDEV_mysql/BIRD_dev.sql)
PG_SRC=$(dump_source minidev/MINIDEV_postgresql/BIRD_dev.sql)
if ! state check --engine mysql --namespace BIRD --source "$MY_SRC"; then
  echo "loading the Mini-Dev MySQL dump"
  my -e "DROP DATABASE IF EXISTS BIRD; CREATE DATABASE BIRD"
  # the mysql client stops at the first error and exits non-zero (set -e, pipefail)
  unzip -p "$ZIP" minidev/MINIDEV_mysql/BIRD_dev.sql | my BIRD
  .venv/bin/python scripts/verify_dump.py --engine mysql   # every table's rows and every key as in the dump
  state record --engine mysql --namespace BIRD --source "$MY_SRC"
fi
if ! state check --engine postgresql --namespace public --source "$PG_SRC"; then
  echo "loading the Mini-Dev PostgreSQL dump"
  pg -d postgres -c 'DROP DATABASE IF EXISTS "BIRD"' -c 'CREATE DATABASE "BIRD"'
  # the dump assigns its tables to the role of its author; that role exists (without login), so
  # every statement of the dump must succeed: psql stops at the first error and exits non-zero
  pg -d postgres -c "DO \$\$ BEGIN IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 'xiaolongli') THEN CREATE ROLE xiaolongli NOLOGIN; END IF; END \$\$;"
  unzip -p "$ZIP" minidev/MINIDEV_postgresql/BIRD_dev.sql | pg -d BIRD -v ON_ERROR_STOP=1
  .venv/bin/python scripts/verify_dump.py --engine postgresql   # every table's rows and every key as in the dump
  state record --engine postgresql --namespace public --source "$PG_SRC"
  RELOADED_PG=1
fi

# 3. train databases: loaded again whenever the SQLite file or the server content changed
TRAIN_DIR="$(grep '^SSQ_BIRD_TRAIN_DB_DIR=' .env.local | cut -d= -f2-)"
for db in $TRAIN_DBS; do
  src="$TRAIN_DIR/$db/$db.sqlite"
  SRC="{\"sqlite\": \"$db.sqlite\", \"sqliteSha256\": \"$(shasum -a 256 "$src" | cut -d' ' -f1)\"}"
  for e in mysql postgresql; do
    if [ "${RELOADED_PG:-0}" = 1 ] && [ "$e" = postgresql ] || ! state check --engine "$e" --namespace "$db" --source "$SRC"; then
      .venv/bin/python scripts/sqlite_to_server.py --engine "$e" --namespace "$db" "$src"
      state record --engine "$e" --namespace "$db" --source "$SRC"
    fi
  done
done

# 4. read-only users. kord_reader may read every namespace (diagnostics); the builder and the
# scoring connect as kord_r_<database>, which may read that database's tables only.
my -e "CREATE USER IF NOT EXISTS 'kord_reader'@'%' IDENTIFIED BY '$READER_PASSWORD';
       ALTER USER 'kord_reader'@'%' IDENTIFIED BY '$READER_PASSWORD';
       GRANT SELECT, SHOW VIEW ON BIRD.* TO 'kord_reader'@'%';"
for db in $TRAIN_DBS; do my -e "GRANT SELECT, SHOW VIEW ON \`$db\`.* TO 'kord_reader'@'%'"; done
pg -d BIRD <<SQL
DO \$\$ BEGIN
  IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 'kord_reader') THEN
    CREATE ROLE kord_reader LOGIN;
  END IF;
END \$\$;
ALTER ROLE kord_reader PASSWORD '$READER_PASSWORD';
ALTER ROLE kord_reader SET default_transaction_read_only = on;
REVOKE CREATE ON SCHEMA public FROM PUBLIC;
GRANT CONNECT ON DATABASE "BIRD" TO kord_reader;
GRANT USAGE ON SCHEMA public TO kord_reader;
GRANT SELECT ON ALL TABLES IN SCHEMA public TO kord_reader;
SQL
for db in $TRAIN_DBS; do
  pg -d BIRD -c "GRANT USAGE ON SCHEMA $db TO kord_reader" -c "GRANT SELECT ON ALL TABLES IN SCHEMA $db TO kord_reader"
done
MINIDEV_DIR="$(grep '^SSQ_BIRD_MINIDEV_SQLITE_DIR=' .env.local | cut -d= -f2-)"
for dir in "$MINIDEV_DIR"/*/; do
  db=$(basename "$dir")
  state grant --engine mysql --namespace BIRD --database "$db" --descriptions "$dir/database_description"
  state grant --engine postgresql --namespace public --database "$db" --descriptions "$dir/database_description"
done
for db in $TRAIN_DBS; do
  state grant --engine mysql --namespace "$db" --database "$db"
  state grant --engine postgresql --namespace "$db" --database "$db"
done

set_env() {  # set_env KEY VALUE: replaces or appends the line in .env.local without printing it
  .venv/bin/python - "$1" "$2" <<'PY'
import sys
from pathlib import Path
key, value = sys.argv[1], sys.argv[2]
path = Path(".env.local")
lines = [l for l in path.read_text(encoding="utf-8").splitlines() if not l.startswith(key + "=")]
path.write_text("\n".join(lines + [f"{key}={value}"]) + "\n", encoding="utf-8")
PY
}
set_env SSQ_MYSQL_URL "mysql://kord_reader:$READER_PASSWORD@127.0.0.1:13306"
set_env SSQ_POSTGRESQL_URL "postgresql://kord_reader:$READER_PASSWORD@127.0.0.1:15432/BIRD"
echo "ready: MySQL 127.0.0.1:13306 and PostgreSQL 127.0.0.1:15432 (Mini-Dev in BIRD, train: $TRAIN_DBS); SSQ_MYSQL_URL and SSQ_POSTGRESQL_URL set in .env.local"
