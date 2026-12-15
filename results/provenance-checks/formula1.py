"""Post hoc execution check on the 55 Mini-Dev SQLite Formula 1 questions.

Usage: python formula1.py /path/to/kord-evaluation-answers-2026-11-29.tar.gz /path/to/mini-dev
Uses the first single-turn Haiku 5.5 runs without hints. The reference result
sets always come from the original snapshot. Both connections are read-only
for scoring. A temporary view on one connection treats q2 and q3 blanks as NULL.
"""
import hashlib
import json
from pathlib import Path
import sqlite3
import sys
import tarfile
import time

if len(sys.argv) != 3:
    raise SystemExit(__doc__)
archive, data = map(Path, sys.argv[1:])
db = data / 'sqlite/formula_1/formula_1.sqlite'
questions = data / 'annotations/mini_dev_sqlite.jsonl'
for path, digest in (
    (archive, 'a5881764b1fab44470ad2d06d0231a49c8c6ec630849a8aeec4ab2a50a92b83c'),
    (db, '79770caf966707e35516fa566e24b40ae515c74ec1ec4631235245645b87b24d'),
    (questions, '926af2a0d1b47e5d0d15a7aa8a34d4721007f4550a881555b6a89496b54a2606')
):
    with path.open('rb') as f:
        if hashlib.file_digest(f, 'sha256').hexdigest() != digest:
            raise SystemExit(f'Unexpected file version: {path}')

runs = {}
answers = {}
with tarfile.open(archive, 'r:gz') as f:
    for entry in f:
        p = Path(entry.name)
        if not entry.isfile() or 'fixed-prompt-dev' not in p.parts:
            continue
        name = p.parts[p.parts.index('fixed-prompt-dev') + 1]
        if not name.startswith('nohints-minidev-') or not name.endswith('-haiku-5.5'):
            continue
        suffix = name.removeprefix('nohints-minidev-').removesuffix('-haiku-5.5')
        dialect, context = suffix.split('-', 1)
        if context not in ('schema', 'bundle'):
            continue
        if p.name == 'scores.json':
            runs[dialect, context] = json.load(f.extractfile(entry))['results']
        elif dialect == 'sqlite' and p.parent.name == 'answers' and p.stem.startswith('formula_1-'):
            answers[context, p.stem] = json.load(f.extractfile(entry))['sql']

def correct(dialect, context, task):
    return runs[dialect, context][task]['outcome'] == 'correct'

print('Haiku 5.5, Mini-Dev, first run without hints. Counts of correct answers.')
for prefix in ('formula_1-', 'thrombosis_prediction-', ''):
    counts = []
    for context in ('schema','bundle'):
        selected = [(d,t) for d in ['sqlite', 'mysql', 'postgresql']
                    for t in runs[d,context] if t.startswith(prefix)]
        counts.append(sum(correct(d,context,t) for d,t in selected))
    print(prefix.rstrip('-') or 'all', 'pairs', len(selected), 'schema', counts[0],
          'schema + KORD', counts[1], 'change in pp', round(100*(counts[1]-counts[0])/len(selected),2))

uri = db.resolve().as_uri() + '?mode=ro&immutable=1'
original = sqlite3.connect(uri, uri=True)
normalized = sqlite3.connect(uri, uri=True)
normalized.execute("""CREATE TEMP VIEW qualifying AS
    SELECT qualifyId, raceId, driverId, constructorId, number, position, q1,
           NULLIF(q2, '') AS q2, NULLIF(q3, '') AS q3
    FROM main.qualifying""")
for conn in (original, normalized):
    conn.execute("PRAGMA query_only=ON")
    conn.execute("PRAGMA trusted_schema=OFF")
print('SQLite empty strings in qualifying (q2, q3)',
      original.execute("SELECT SUM(q2=''), SUM(q3='') FROM qualifying").fetchone())

def rows(conn, query):
    deadline = time.monotonic() + 30
    conn.set_progress_handler(lambda: int(time.monotonic() > deadline), 50000)
    try:
        return set(conn.execute(query))
    finally:
        conn.set_progress_handler(None, 0)

gold = {}
for line in questions.read_text().splitlines():
    item = json.loads(line)
    if item['db_id'] == 'formula_1':
        key = f"formula_1-{item['question_id']:05d}"
        gold[key] = rows(original, item['SQL'])
assert len(gold) == 55 and len(answers) == 110

print('Reference results fixed on the original SQLite database. Only generated queries see the view.')
for context in ('schema', 'bundle'):
    before, after = set(), set()
    for task, reference in gold.items():
        sql = answers[context, task]
        if rows(original, sql) == reference:
            before.add(task)
        if rows(normalized, sql) == reference:
            after.add(task)
        assert correct('sqlite', context, task) == (task in before), (context, task)
    print(context, 'original', len(before), 'view', len(after), 'out of', len(gold))
    print('New matches', sorted(after - before))
    print('Lost matches', sorted(before - after))
original.close()
normalized.close()
