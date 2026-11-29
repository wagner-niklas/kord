"""Technical repeats: find replies a model deployment cut off, and remove them so that the next start of the
run repeats the call for that question.

A reply counts as cut off when the endpoint reports a normal stop ("stop") but the reply leaves its last
``` block open or holds no code block at all: the generation ended inside the answer, not after it. On the
self-hosted mistral-small-4 (vLLM, NVFP4 weights) this happens with long prompts and depends on the server's
load; a repeated call for the same question gets a complete reply. This formatting heuristic can also select a refusal or unfenced SQL. It does not establish the server-side cause.

Everything else is the model's answer and is kept, whatever its SQL does: wrong results, SQL errors,
timeouts, and replies that reach the output limit (finish reason "length", the same limit for every model).

A question gets at most MAX_CALLS calls; the first complete reply is kept, and a reply still cut off after
MAX_CALLS calls is scored as it is. Each removed reply is appended to <run>/technical-repeats.json (task,
completion tokens, the end of the reply), so the technical repeats per run can be reported. New repeats also archive the full original answer and usage. Historical logs contain only tails and completion counts. Run this utility only while answering and scoring are stopped.

  .venv/bin/python -m evaluation.technical_repeats work/fixed-prompt/<run-id>     # prints how many were removed"""
from __future__ import annotations

import json
import hashlib
import fcntl
import sys
from collections import Counter
from pathlib import Path

MAX_CALLS = 5


def cut_off(answer: dict) -> bool:
    reply = answer.get("reply", "")
    return answer.get("finishReason") == "stop" and ("```" not in reply or reply.count("```") % 2 == 1)


def prune(run: Path) -> int:
    """Prepare offline repeats. Stop the answering and scoring runners before calling this."""
    with (run / ".technical-repeats.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        return _prune(run)


def _prune(run: Path) -> int:
    log = run / "technical-repeats.json"
    previous = json.loads(log.read_text(encoding="utf-8")) if log.is_file() else []
    calls = Counter(x["task"] for x in previous)
    removed = 0
    for path in sorted((run / "answers").glob("*.json")):
        raw = path.read_bytes()
        a = json.loads(raw)
        digest = hashlib.sha256(raw).hexdigest()
        # Recover an interruption after journaling but before removing this answer.
        pending = next((x for x in reversed(previous)
                        if x["task"] == a["task"]), None)
        journaled = pending and pending.get("answerSha256") == digest and pending.get("answerMtimeNs") == path.stat().st_mtime_ns
        if journaled or (cut_off(a) and calls[a["task"]] + 1 < MAX_CALLS):
            if not journaled:
                archive = run / "technical-repeat-answers"
                archive.mkdir(exist_ok=True)
                archived = archive / f"{path.stem}-{calls[a['task']] + 1}.json"
                archived.write_bytes(raw)
                previous.append({"task": a["task"], "completionTokens": a.get("completionTokens"),
                                 "promptTokens": a.get("promptTokens"), "replyTail": a["reply"][-200:],
                                 "answerSha256": digest, "answerMtimeNs": path.stat().st_mtime_ns, "answerFile": str(archived.relative_to(run))})
                temporary = log.with_suffix(".json.tmp")
                temporary.write_text(json.dumps(previous, indent=1) + "\n", encoding="utf-8")
                temporary.replace(log)
                calls[a["task"]] += 1
            # Scores describe the old answer and must be regenerated.
            (run / "scores.json").unlink(missing_ok=True)
            path.unlink()
            removed += 1
    return removed


if __name__ == "__main__":
    print(prune(Path(sys.argv[1])))
