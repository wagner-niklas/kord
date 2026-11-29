#!/usr/bin/env bash
# Prepares a fresh checkout of KORD.
#
#   ./init.sh                   BIRD dev, BIRD train and BIRD Mini-Dev
#   BIRD_TRAIN=0 ./init.sh      without BIRD train (saves an 8.9 GB download)
#   BIRD_MINIDEV=0 ./init.sh    without BIRD Mini-Dev (needs no Docker then)
#
# 1. Requires .env.local in the repository root and aborts without it.
# 2. Downloads the SQLite databases, checks their SHA-256 and unpacks them into
#    external/data/ (classic BIRD has no repository of its own; its data are the
#    archives below):
#      bird-dev/dev_20240627/              classic BIRD dev (1,534 questions, 11 databases)
#      bird-dev-20251106/                  corrected BIRD dev annotations (2025-11-06):
#                                          questions, evidence and gold SQL for the same
#                                          databases; the reference for evaluation
#      bird-train/train/                   classic BIRD train (69 databases), unless BIRD_TRAIN=0
#    Each BIRD database sits in <split>_databases/<db>/ with <db>.sqlite and
#    database_description/*.csv. The BIRD questions and gold SQL arrive in the
#    same archives; nothing that builds bundles may read them. The dev.json and
#    dev.sql inside dev_20240627/ are the superseded 2024 annotations; the
#    corrected release is fetched separately from Hugging Face at a pinned
#    commit, as BIRD advises existing database users, without new databases.
#
# 3. Checks that every SQLite file opens read-only, removes its write permission
#    and adds missing SSQ_* path keys to .env.local; existing keys are kept.
# 4. BIRD Mini-Dev (2026 release "Mini-Dev 1024"), unless BIRD_MINIDEV=0:
#      bird-mini-dev/annotations/          500 aligned questions per dialect (SQLite,
#                                          MySQL, PostgreSQL), manifest and dataset card
#                                          from Hugging Face at a pinned commit
#      bird-mini-dev/sqlite/<db>/          the Mini-Dev SQLite snapshot of each database
#                                          and Mini-Dev's own database_description/
#    BIRD Mini-Dev is kept apart from BIRD dev: no file of the dev archive is used.
#    Its databases differ from dev in 5 of 11 cases, so the SQLite files come from
#    BIRD's 2026 per-database images, pinned by digest. init.sh never starts these
#    containers: it creates one, copies /opt/dii/seed.sqlite out, removes the
#    container, checks the SHA-256 and removes the images at the end. The images
#    carry no description files; they come from Mini-Dev's complete package
#    (minidev_0703.zip, linked by BIRD), read straight from the archive without
#    unpacking it, with database_description/PROVENANCE.json (archive, path, file
#    hashes, target snapshot). MySQL and PostgreSQL images are not fetched until
#    the pipeline has server adapters.
#
# Space without train: about 0.8 GB of archives
# (kept in external/downloads) and 3 GB unpacked. Train adds 8.9 GB of archive
# and roughly 30 GB unpacked. Needs curl, unzip, python3, shasum or sha256sum,
# and for Mini-Dev a running Docker: checked before any download, and only while a
# Mini-Dev SQLite file is still missing.
#
# Idempotent: a clone at its pinned commit, a downloaded archive with the right
# checksum and a finished unpack are kept, and keys already in .env.local are
# left alone, so a second run downloads and unpacks nothing. Archive checksums
# are cached next to the archive (<archive>.sha256, keyed by size and mtime), so
# a repeated run does not re-hash gigabytes. Override a pin through the
# environment, e.g. BIRD_DEV_SHA256=<sha> ./init.sh
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT"

# Step 1: configuration must exist before anything is fetched.
if [ ! -f "$ROOT/.env.local" ]; then
  echo "init.sh: .env.local not found in $ROOT. Create it, then run ./init.sh again." >&2
  exit 1
fi
echo ".env.local found"

EXTERNAL_DIR="${EXTERNAL_DIR:-$ROOT/external}"
DOWNLOAD_DIR="${DOWNLOAD_DIR:-$EXTERNAL_DIR/downloads}"
DATA_DIR="${DATA_DIR:-$EXTERNAL_DIR/data}"

BIRD_HOST="https://bird-bench.oss-cn-beijing.aliyuncs.com"
BIRD_DEV_URL="${BIRD_DEV_URL:-$BIRD_HOST/dev.zip}"
BIRD_DEV_SHA256="${BIRD_DEV_SHA256:-cdd6d19faeb45a23970b98d3ef6c40a87987c95459c2cf12076897a60cf5a630}"
# Corrected dev annotations (bird-sql-dev-1106), Hugging Face dataset
# birdsql/bird_sql_dev_20251106 at a pinned commit, CC BY-SA 4.0.
BIRD_DEV_1106_REV="${BIRD_DEV_1106_REV:-3c11fb193e5439b338e23677fa0aae11e8b85db9}"
BIRD_DEV_1106_BASE="https://huggingface.co/datasets/birdsql/bird_sql_dev_20251106/resolve/$BIRD_DEV_1106_REV"
BIRD_DEV_1106_SHA256="${BIRD_DEV_1106_SHA256:-ffd8018378ddb1a8794753e0a31cfc81862ff7318a5184c22f3dc4ce03a03feb}"
BIRD_DEV_1106_CARD_SHA256="${BIRD_DEV_1106_CARD_SHA256:-2ed0fcf8e873ef953d70bcf5e96042155b86a534d7b7c550509f7903dbfaeed5}"
BIRD_TRAIN="${BIRD_TRAIN:-1}"
# BIRD Mini-Dev 2026 ("Mini-Dev 1024"), Hugging Face dataset birdsql/bird_mini_dev
# at a pinned commit, CC BY-SA 4.0. The jsonl checksums equal data/manifest.json.
BIRD_MINIDEV="${BIRD_MINIDEV:-1}"
BIRD_MINIDEV_REV="${BIRD_MINIDEV_REV:-5b256b5a9c17478f06ed6912612e9a14d17065c8}"
BIRD_MINIDEV_BASE="https://huggingface.co/datasets/birdsql/bird_mini_dev/resolve/$BIRD_MINIDEV_REV"
BIRD_MINIDEV_FILES="
data/mini_dev_sqlite.jsonl      926af2a0d1b47e5d0d15a7aa8a34d4721007f4550a881555b6a89496b54a2606
data/mini_dev_mysql.jsonl       4012f6afbcbe12733e64ac563192ff80d87a2664d55f41fe55a3bc71e15cfdc6
data/mini_dev_postgresql.jsonl  ff8b561724d8e643bc906434e9e612cc43a782a385764f1c288ffe82c73cbc2c
data/manifest.json              66ddb0e39e4ee6a443abff8e8f915674ec1602a36e9f1c763f4750414bcf4611
README.md                       ca606afa71af7ed78b6cb72dccb9108d28ff8e3eaefc521cec044337b5e2d639
"
# BIRD's fixed-prompt baseline inputs at the same commit (baseline_inference/): one ready prompt
# per question and dialect, BIRD's template and its schema texts; used by
# evaluation/fixed_prompt.py, which adds a bundle or the description files to these prompts.
BIRD_MINIDEV_BASELINE_FILES="
baseline_inference/README.md                  dec14c3835fb08406e58312ba0eca13e00cea621c185bc3cf2852ab9c14726ca
baseline_inference/prompt_template.txt        62b75a140957583fb04f9cfa8962f704332f3e3cb437ddd2784783e9ee7b176a
baseline_inference/mini_dev_sqlite.jsonl      b060ee9cb69be62a052f5e40367afeb2cf08f345f15ca318fd9a0f9bf52d53ef
baseline_inference/mini_dev_mysql.jsonl       0c40ce1a936f5348a4f30dc4c8f409bb811ab2c166f92434a4d7e4569271efc4
baseline_inference/mini_dev_postgresql.jsonl  f745c324fe3ddc6d1f683d9713e9afe480addf59d71e413dfbccc1333eb11dab
baseline_inference/schemas/sqlite.json        5176e324a72e80a8a37a12285596d123e0ba6c310dceaa9f13a1e413ee88ff5b
baseline_inference/schemas/mysql.json         5b02cc1dcef5d505687ed5e02964fe6c7708aa755e9abc70a17a1243f858e0ce
baseline_inference/schemas/postgresql.json    32b57c6e29601c6b6da629f38472c63b057279a14c4bb2678a20d4663a1d0799
"
# Per-database SQLite images (tag harbor-minidev1024-r1-<db>-<sha12>-1e876b3a),
# pinned by digest; the second column is the SHA-256 of the seed.sqlite inside
# (measured on first extraction, 2026-11-11; its first 12 digits equal the tag).
BIRD_MINIDEV_SQLITE_REPO="${BIRD_MINIDEV_SQLITE_REPO:-docker.io/3036197201/bird-mini-dev-sqlite}"
# Mini-Dev complete package (2025-07-03), linked from the Mini-Dev README; only its
# database_description/ files are used. Its SQLite files equal the 2026 snapshots
# except toxicology, where 2026 adds an empty table.
BIRD_MINIDEV_PACKAGE_URL="${BIRD_MINIDEV_PACKAGE_URL:-https://drive.usercontent.google.com/download?id=13VLWIwpw5E3d5DUkMvzw7hvHE67a4XkG&export=download&confirm=t}"
BIRD_MINIDEV_PACKAGE_SHA256="${BIRD_MINIDEV_PACKAGE_SHA256:-aeb211c0e39010bbdae3838bb5e8bd27dc446ed77495b1709f85ccc9bf67f2be}"
BIRD_MINIDEV_SQLITE_IMAGES="
california_schools       c0903eec662e63068fd1d14403d3d6c1d473287fc10c4356333ea58f878db983 sha256:b8ea3a7fe04f58759b7fe98644e7058b8c4ff525355cb7586febeeb63a0c121a
card_games               c98bdb57fe7474da798b407785544b9af0daaad5d61fd21e2a73309493bc1227 sha256:c9345f39f69480bd17d9e5356fbaa6f1cda89a069301346fb2460bf18deffb72
codebase_community       92101be6d2a9f6adceea59d38f6d1c556087f9eea1432432a21268cb1348036d sha256:c5b556a03d347f5db7400cf0d508dcdcd7e4a2b8d49acb9da33388f4fffa6a20
debit_card_specializing  b3d149ad05746dbbe5116e229e17e18f09c39db43cf117d9ef3441753608b691 sha256:166de7abfaa4c0b8c60af1a7898abc04c62ff0418935e53191f04adae95d03f8
european_football_2      f72f5c9b990371417288a67b27a02e601ef904d45525c2c9f7931fb01001c536 sha256:630db78e1d9d7f1259ecd9a97a3fff99932b24d075a349c8745f5f1a2f16b9d9
financial                d15d89cdb068a202b6f2b99342af44dffc1d52545b39ceaf62efdc0ba570101e sha256:c678e1edaa17fe22bb9d4bf45e6621f4750eaa28bba5cdbdda2970e358ecf5ca
formula_1                79770caf966707e35516fa566e24b40ae515c74ec1ec4631235245645b87b24d sha256:25d76864a497cafdc8e58aaec7553107b82a28cd0edbfea4f3369a86e7c4addd
student_club             eb89bcfe97eefa386a27904ec5aa15159811a7eac894ec659a36e48fa9f76b77 sha256:a62c4a2ba595b800a0200194495327e80cd7874a83f7a2b1c0b95fdb65e7f385
superhero                75e94a2c3236ee3bb2c01fb97a1c4b4c1c269bcefd4eab1d04be323d2d0825b1 sha256:047c2c31643ccd07381777b7ceecccf7074a5735cad564c586cbfbca9aee99c2
thrombosis_prediction    87583183c3dc472fba04de702965560a9d7c0a548836613f242317e0eeb83f00 sha256:78c9cac364191a9f69541816094b96a3283135bfd3b48117b93b9f9e156f34aa
toxicology               4df4094208e0799d5e5f0e2b5bc5c415cf87b1208ebaf8f4c14c7af445b682c5 sha256:45cd9fe1cf8a131af3bc009e30092864c30038c0981c47a75616f982ac0feaa8
"
BIRD_TRAIN_URL="${BIRD_TRAIN_URL:-$BIRD_HOST/train.zip}"
BIRD_TRAIN_SHA256="${BIRD_TRAIN_SHA256:-66e9e3115b59559554013aa3b124156249f30437a6b4e4f96de3d2dfb5ae8cbc}"

for tool in curl unzip; do
  command -v "$tool" >/dev/null 2>&1 || { echo "init.sh: $tool is required" >&2; exit 1; }
done

# Docker is needed only to extract the Mini-Dev SQLite files from BIRD's images.
require_docker() {
  if ! command -v docker >/dev/null 2>&1; then
    echo "init.sh: Docker is not installed, but it is needed once to extract the BIRD Mini-Dev" >&2
    echo "         SQLite databases. Install Docker (https://docs.docker.com/get-docker/), or run" >&2
    echo "         BIRD_MINIDEV=0 ./init.sh to set up everything except Mini-Dev." >&2
    exit 1
  fi
  if ! docker info >/dev/null 2>&1; then
    echo "init.sh: Docker is installed but not running (its daemon does not answer). Start Docker" >&2
    echo "         and run ./init.sh again, or run BIRD_MINIDEV=0 ./init.sh to skip Mini-Dev." >&2
    exit 1
  fi
}

# Checked before any download, so a missing Docker does not stop the run halfway.
# Once all Mini-Dev SQLite files exist, a rerun needs no Docker.
if [ "$BIRD_MINIDEV" = "1" ]; then
  while read -r db _; do
    if [ -n "$db" ] && [ ! -f "$DATA_DIR/bird-mini-dev/sqlite/$db/$db.sqlite" ]; then
      require_docker
      echo "Docker is available for the Mini-Dev extraction"
      break
    fi
  done <<< "$BIRD_MINIDEV_SQLITE_IMAGES"
fi
if command -v shasum >/dev/null 2>&1; then
  sha256() { shasum -a 256 "$1" | cut -d' ' -f1; }
elif command -v sha256sum >/dev/null 2>&1; then
  sha256() { sha256sum "$1" | cut -d' ' -f1; }
else
  echo "init.sh: shasum or sha256sum is required" >&2; exit 1
fi

# size and mtime of a file (GNU stat first: BSD stat rejects -c, while GNU stat
# would accept -f with another meaning)
file_sig() { stat -c '%s %Y' "$1" 2>/dev/null || stat -f '%z %m' "$1"; }

# SHA-256 of a file, cached in <file>.sha256 as long as size and mtime match.
checksum() {   # file
  local file="$1" cache="$1.sha256" sig sum
  sig="$(file_sig "$file")"
  if [ -f "$cache" ] && [ "$(sed -n 1p "$cache")" = "$sig" ]; then
    sed -n 2p "$cache"
    return
  fi
  sum="$(sha256 "$file")"
  printf '%s\n%s\n' "$sig" "$sum" > "$cache"
  echo "$sum"
}

# An archive with an empty expected checksum is accepted once and its checksum
# printed, so it can be pinned through the matching *_SHA256 variable.
download() {   # url file sha256
  local url="$1" file="$2" want="$3"
  if [ -s "$file" ] && { [ -z "$want" ] || [ "$(checksum "$file")" = "$want" ]; }; then
    echo "$file present${want:+, checksum ok}"
    return
  fi
  mkdir -p "$(dirname "$file")"
  echo "downloading $(basename "$file")"
  curl -L --fail --retry 3 --progress-bar -o "$file.part" "$url"
  local got
  got="$(sha256 "$file.part")"
  if [ -z "$want" ]; then
    echo "init.sh: no pinned checksum for $(basename "$file"); its SHA-256 is $got" >&2
  elif [ "$got" != "$want" ]; then
    echo "init.sh: checksum differs for $(basename "$file"): expected $want, got $got" >&2
    echo "         kept as $file.part for inspection" >&2
    exit 1
  fi
  mv -f "$file.part" "$file"   # -f: the corrected dev file is kept read-only
  printf '%s\n%s\n' "$(file_sig "$file")" "$got" > "$file.sha256"
  echo "$file downloaded${want:+, checksum ok}"
}

strip_macos() { find "$1" \( -name '__MACOSX' -o -name '._*' -o -name '.DS_Store' \) -prune -exec rm -rf {} +; }

# Unpacks an archive, then any nested *_databases.zip it contains, and marks
# the result with the archive checksum.
unpack() {   # archive dir
  local archive="$1" dir="$2"
  local sum
  sum="$(checksum "$archive")"
  if [ -f "$dir/.unpacked" ] && [ "$(cat "$dir/.unpacked")" = "$sum" ]; then
    echo "$dir already unpacked"
    return
  fi
  rm -rf "$dir"
  mkdir -p "$dir"
  echo "unpacking $(basename "$archive") into $dir"
  unzip -q -o "$archive" -d "$dir"
  # macOS archive leftovers; removed first, because __MACOSX holds AppleDouble
  # files such as ._train_databases.zip that are not archives
  strip_macos "$dir"
  local inner
  while IFS= read -r inner; do
    echo "unpacking nested $(basename "$inner")"
    unzip -q -o "$inner" -d "$(dirname "$inner")"
    rm -f "$inner"
  done < <(find "$dir" -name '*_databases.zip' ! -name '._*' -type f)
  strip_macos "$dir"
  echo "$sum" > "$dir/.unpacked"
}

count_sqlite() { find "$1" -name '*.sqlite' -type f | wc -l | tr -d ' '; }

# Copies the SQLite seed of one Mini-Dev database out of its image without
# running the image: create a container, copy the file, remove container and
# image. The file must match the pinned SHA-256 (or its pinned prefix).
minidev_sqlite() {   # db sha digest dir
  local db="$1" want="$2" digest="$3" dir="$4"
  local target="$dir/$db/$db.sqlite" got
  if [ -f "$target" ] && [ "$(checksum "$target" | cut -c1-${#want})" = "$want" ]; then
    echo "$target present, checksum ok"
    return
  fi
  require_docker  # also reached when an existing file fails its checksum
  local image="$BIRD_MINIDEV_SQLITE_REPO@$digest" container
  echo "extracting $db from ${BIRD_MINIDEV_SQLITE_REPO##*/}@${digest:7:12}"
  docker pull --quiet "$image" >/dev/null
  container="$(docker create "$image")"
  mkdir -p "$dir/$db"
  if ! docker cp --quiet "$container:/opt/dii/seed.sqlite" "$target.part"; then
    docker rm "$container" >/dev/null
    echo "init.sh: no /opt/dii/seed.sqlite in $image" >&2
    exit 1
  fi
  docker rm "$container" >/dev/null
  MINIDEV_PULLED="$MINIDEV_PULLED $image"
  got="$(sha256 "$target.part")"
  if [ "${got:0:${#want}}" != "$want" ]; then
    echo "init.sh: checksum differs for Mini-Dev $db: expected $want, got $got" >&2
    echo "         kept as $target.part for inspection" >&2
    exit 1
  fi
  [ "${#want}" -lt 64 ] && echo "init.sh: Mini-Dev $db pinned by prefix only; its SHA-256 is $got" >&2
  mv -f "$target.part" "$target"
  printf '%s\n%s\n' "$(file_sig "$target")" "$got" > "$target.sha256"
}

# Step 2: SQLite databases.
download "$BIRD_DEV_URL" "$DOWNLOAD_DIR/bird-dev.zip" "$BIRD_DEV_SHA256"
unpack "$DOWNLOAD_DIR/bird-dev.zip" "$DATA_DIR/bird-dev"
BIRD_DEV_1106_DIR="$DATA_DIR/bird-dev-20251106"
download "$BIRD_DEV_1106_BASE/data/dev_20251106-00000-of-00001.json" "$BIRD_DEV_1106_DIR/dev_20251106.json" "$BIRD_DEV_1106_SHA256"
download "$BIRD_DEV_1106_BASE/README.md" "$BIRD_DEV_1106_DIR/README.md" "$BIRD_DEV_1106_CARD_SHA256"

if [ "$BIRD_TRAIN" = "1" ]; then
  download "$BIRD_TRAIN_URL" "$DOWNLOAD_DIR/bird-train.zip" "$BIRD_TRAIN_SHA256"
  unpack "$DOWNLOAD_DIR/bird-train.zip" "$DATA_DIR/bird-train"
fi

echo "BIRD dev:              $(count_sqlite "$DATA_DIR/bird-dev") SQLite databases"
[ "$BIRD_TRAIN" = "1" ] && echo "BIRD train:            $(count_sqlite "$DATA_DIR/bird-train") SQLite databases"

# Step 3 (RegisterDbs, docs/METHOD.md §1): check that every SQLite file opens
# read-only, remove its write permission and add missing connection paths to
# .env.local. Existing keys are never changed; no value of the file is printed.
command -v python3 >/dev/null 2>&1 || { echo "init.sh: python3 is required" >&2; exit 1; }

check_dbs() {   # dir
  local dir="$1"
  if [ ! -d "$dir" ]; then
    echo "init.sh: database directory missing: $dir" >&2
    exit 1
  fi
  python3 - "$dir" <<'PY'
import pathlib, sqlite3, sys
root = pathlib.Path(sys.argv[1])
files = sorted(root.rglob("*.sqlite"))
if not files:
    sys.exit(f"init.sh: no .sqlite files under {root}")
for f in files:
    try:
        con = sqlite3.connect(f"file:{f}?mode=ro", uri=True)
        con.execute("SELECT count(*) FROM sqlite_master").fetchone()
        con.close()
    except sqlite3.Error as exc:
        sys.exit(f"init.sh: cannot open {f} read-only: {exc}")
print(f"{len(files)} SQLite databases open read-only under {root}")
PY
  find "$dir" -name '*.sqlite' -type f -exec chmod a-w {} +
}

register() {   # key value
  if grep -q "^$1=" "$ROOT/.env.local"; then
    echo "$1 already set in .env.local; kept"
  else
    [ -n "$(tail -c 1 "$ROOT/.env.local")" ] && echo >> "$ROOT/.env.local"
    echo "$1=$2" >> "$ROOT/.env.local"
    echo "$1 added to .env.local"
  fi
}

rel() { python3 -c 'import os,sys; print(os.path.relpath(sys.argv[1], sys.argv[2]))' "$1" "$ROOT"; }

BIRD_DEV_DB_DIR="$(find "$DATA_DIR/bird-dev" -maxdepth 2 -type d -name 'dev_databases' | head -n 1)"
check_dbs "$BIRD_DEV_DB_DIR"
register SSQ_BIRD_DEV_DB_DIR "$(rel "$BIRD_DEV_DB_DIR")"
# The corrected annotations must cover exactly the local dev databases; only
# counts are printed, never a question or a query.
python3 - "$BIRD_DEV_1106_DIR/dev_20251106.json" "$BIRD_DEV_DB_DIR" <<'CHECK'
import json, pathlib, sys
rows = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
local = {d.name for d in pathlib.Path(sys.argv[2]).iterdir() if (d / f"{d.name}.sqlite").is_file()}
ids = [r["question_id"] for r in rows]
dbs = {r["db_id"] for r in rows}
if len(set(ids)) != len(ids) or dbs != local:
    sys.exit(f"init.sh: corrected dev annotations do not match the local dev databases "
             f"({len(set(ids))} of {len(ids)} ids unique; {len(dbs ^ local)} databases differ)")
print(f"corrected dev annotations: {len(rows)} questions over {len(dbs)} local databases")
CHECK
chmod a-w "$BIRD_DEV_1106_DIR/dev_20251106.json"
register SSQ_BIRD_DEV_ANNOTATIONS "$(rel "$BIRD_DEV_1106_DIR/dev_20251106.json")"
if [ "$BIRD_TRAIN" = "1" ]; then
  # Derived from the dev layout; checked here on the first train download.
  BIRD_TRAIN_DB_DIR="$(find "$DATA_DIR/bird-train" -maxdepth 2 -type d -name 'train_databases' | head -n 1)"
  check_dbs "$BIRD_TRAIN_DB_DIR"
  register SSQ_BIRD_TRAIN_DB_DIR "$(rel "$BIRD_TRAIN_DB_DIR")"
fi

# Step 4: BIRD Mini-Dev annotations and SQLite snapshots.
if [ "$BIRD_MINIDEV" = "1" ]; then
  MINIDEV_DIR="$DATA_DIR/bird-mini-dev"
  MINIDEV_PULLED=""
  while read -r path sum; do
    [ -n "$path" ] || continue
    download "$BIRD_MINIDEV_BASE/$path" "$MINIDEV_DIR/annotations/$(basename "$path")" "$sum"
  done <<< "$BIRD_MINIDEV_FILES"
  while read -r path sum; do
    [ -n "$path" ] || continue
    download "$BIRD_MINIDEV_BASE/$path" "$MINIDEV_DIR/$path" "$sum"
  done <<< "$BIRD_MINIDEV_BASELINE_FILES"
  while read -r db sum digest; do
    [ -n "$db" ] || continue
    minidev_sqlite "$db" "$sum" "$digest" "$MINIDEV_DIR/sqlite"
  done <<< "$BIRD_MINIDEV_SQLITE_IMAGES"
  # The images share their base layers, so they are removed only after all
  # databases are extracted.
  for image in $MINIDEV_PULLED; do docker rmi "$image" >/dev/null 2>&1 || true; done
  download "$BIRD_MINIDEV_PACKAGE_URL" "$DOWNLOAD_DIR/bird-mini-dev-0703.zip" "$BIRD_MINIDEV_PACKAGE_SHA256"
  cat > "$MINIDEV_DIR/sqlite/SOURCES.txt" <<SOURCES
<db>/<db>.sqlite: /opt/dii/seed.sqlite of $BIRD_MINIDEV_SQLITE_REPO, one image per
  database, pinned by digest and SHA-256 in init.sh (BIRD Mini-Dev 2026, "Mini-Dev 1024").
<db>/database_description/: Mini-Dev's own description files from its complete
  package minidev_0703.zip (SHA-256 $BIRD_MINIDEV_PACKAGE_SHA256),
  minidev/MINIDEV/dev_databases/<db>/database_description/. No dev file is used.
  Tables without a description (toxicology.element, new in 2026) stay undescribed.
<db>/database_description/PROVENANCE.json: machine-readable origin (archive, path,
  file hashes) and the target snapshot. The pipeline verifies it against the
  snapshot and the CSV files and publishes it.
SOURCES
  check_dbs "$MINIDEV_DIR/sqlite"
  # Question-independent descriptions from Mini-Dev's own package, read from the
  # archive. A copy is kept only while manifest, package files, copies and target
  # snapshot still agree; otherwise it is rebuilt.
  python3 - "$MINIDEV_DIR/sqlite" "$DOWNLOAD_DIR/bird-mini-dev-0703.zip" "$BIRD_MINIDEV_PACKAGE_SHA256" <<'PROV'
import hashlib, json, pathlib, shutil, sys, zipfile

mini, package, archive_sha = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]), sys.argv[3]
FORMAT = "kord/description-provenance/2"
MANIFEST = "PROVENANCE.json"
PREFIX = "minidev/MINIDEV/dev_databases/"
URL = "https://drive.google.com/file/d/13VLWIwpw5E3d5DUkMvzw7hvHE67a4XkG/view"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def cached_sha(path):
    """Same cache as checksum() in init.sh: <file>.sha256 holds 'size mtime' and the digest."""
    st = path.stat()
    cache = path.with_name(path.name + ".sha256")
    if cache.is_file():
        lines = cache.read_text().splitlines()
        if len(lines) >= 2 and lines[0] == f"{st.st_size} {int(st.st_mtime)}":
            return lines[1]
    return sha(path.read_bytes())


def csvs(directory):
    return {p.name: sha(p.read_bytes()) for p in sorted(directory.iterdir())
            if p.is_file() and p.suffix.lower() == ".csv"}


# <db>/database_description/<file>.csv members only; macOS copies and other paths are ignored
members = {}
with zipfile.ZipFile(package) as archive:
    for name in archive.namelist():
        if not name.startswith(PREFIX) or not name.lower().endswith(".csv"):
            continue
        parts = name[len(PREFIX):].split("/")
        if len(parts) != 3 or parts[1] != "database_description" or parts[2].startswith((".", "_")):
            continue
        members.setdefault(parts[0], {})[parts[2]] = archive.read(name)

kept = rebuilt = 0
for db_dir in sorted(p for p in mini.iterdir() if p.is_dir()):
    db = db_dir.name
    if db not in members:
        sys.exit(f"init.sh: no description files for {db} in the Mini-Dev package")
    files = {name: sha(data) for name, data in sorted(members[db].items())}
    target_sha = cached_sha(db_dir / f"{db}.sqlite")
    dst = db_dir / "database_description"
    manifest_path = dst / MANIFEST
    if manifest_path.is_file():
        try:
            old = json.loads(manifest_path.read_text(encoding="utf-8"))
        except ValueError:
            old = {}
        if (old.get("format") == FORMAT and old.get("origin", {}).get("archiveSha256") == archive_sha
                and old.get("files") == files and csvs(dst) == files
                and old.get("target", {}).get("snapshotSha256") == target_sha):
            kept += 1
            continue
    if dst.exists():
        shutil.rmtree(dst)
    dst.mkdir()
    for name, data in members[db].items():
        (dst / name).write_bytes(data)
    manifest = {
        "format": FORMAT,
        "database": db,
        "origin": {"label": "BIRD Mini-Dev complete package minidev_0703.zip (2025-07-03)", "url": URL,
                   "archiveSha256": archive_sha, "path": f"{PREFIX}{db}/database_description"},
        "target": {"label": "BIRD Mini-Dev 2026 SQLite snapshot (Mini-Dev 1024)", "snapshotSha256": target_sha},
        "files": files,
    }
    manifest_path.write_text(json.dumps(manifest, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    for f in dst.iterdir():
        f.chmod(0o444)
    rebuilt += 1
print(f"Mini-Dev descriptions: {kept} up to date, {rebuilt} written from the Mini-Dev package")
PROV
  register SSQ_BIRD_MINIDEV_SQLITE_DIR "$(rel "$MINIDEV_DIR/sqlite")"
  # The annotations must cover exactly the Mini-Dev databases with 500 aligned
  # ids per dialect; only counts are printed, never a question or a query.
  python3 - "$MINIDEV_DIR/annotations" "$MINIDEV_DIR/sqlite" <<'CHECK'
import json, pathlib, sys
ann, root = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
local = {d.name for d in root.iterdir() if (d / f"{d.name}.sqlite").is_file()}
ids = None
for dialect in ("sqlite", "mysql", "postgresql"):
    rows = [json.loads(l) for l in (ann / f"mini_dev_{dialect}.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    these = sorted(r["question_id"] for r in rows)
    dbs = {r["db_id"] for r in rows}
    if these != list(range(500)) or not dbs <= local:
        sys.exit(f"init.sh: Mini-Dev {dialect} annotations do not match: {len(rows)} rows, "
                 f"{len(dbs - local)} unknown databases")
    if ids is not None and ids != {r["question_id"]: r["db_id"] for r in rows}:
        sys.exit(f"init.sh: Mini-Dev {dialect} ids are not aligned with sqlite")
    ids = {r["question_id"]: r["db_id"] for r in rows}
print(f"Mini-Dev annotations: 3 x 500 aligned questions over {len(local)} local SQLite databases")
CHECK
  chmod a-w "$MINIDEV_DIR"/annotations/mini_dev_*.jsonl
  register SSQ_BIRD_MINIDEV_ANNOTATIONS_DIR "$(rel "$MINIDEV_DIR/annotations")"
fi
chmod 600 "$ROOT/.env.local"
echo "init.sh: done"
