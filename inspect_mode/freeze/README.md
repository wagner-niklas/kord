# Frozen inspection protocol

`analyst-7a7b17455081.py` is the protocol as frozen on 2026-11-28 after the final train check
(`train50-haiku-bird-bundle`), byte for byte, and `SHA256` holds its hash. Every Mini-Dev inspection run
records this hash in its `manifest.json` (`protocolSha256`).

`../analyst.py` differs from the frozen copy only as follows (`changes.diff`, 44 changed lines):

- The folder was renamed from `experimental_agent` to `inspect_mode`, and the work directory from
  `work/experimental-agent` to `work/inspect-mode`.
- A repeated query is recognised with the case of quoted literals and identifiers kept, so a correction
  that only changes `'ABC'` to `'abc'` is executed instead of being taken as a repeat.
- Queries on SQLite files may only read: an authorizer denies everything else, such as `VACUUM INTO`,
  `ATTACH` and `PRAGMA`, which `mode=ro` alone did not all prevent.
- Usage and cost count every model call, the cut-off attempts that were repeated included.

None of these changes affects a run made with the frozen copy. In those twelve Mini-Dev inspection runs (Claude Haiku, Sonnet and Opus), no repeated query
differed from the earlier one in case, every executed query was a read, all 2,279 SQLite queries give the
same status under the authorizer, and no question had a technical repeat. Turn texts, limits and scoring
are unchanged. The current file's hash is `ff0f3cb82d5f88eb6b3dcd1d58051e0f62c8a7e628f51a513b70c755e728b8c9`. Because `run` compares the file's hash with a run's
manifest, the completed runs cannot be resumed with it. They are complete, and new runs record the new hash.

The six Mistral Small 4 runs on Mini-Dev (29 November 2026) were made with the current file and record its hash.
