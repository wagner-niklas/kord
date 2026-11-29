"""Model access: prompt loading, placeholder filling, cache, budget and modes.

Modes:
  live     calls the OpenAI-compatible endpoint from .env.local
  replay   answers only from the recorded answers of a live build (no key, no call); a request
           without a recorded answer stops the run (ReplayMissing)
  fake     returns minimal valid answers without a network call (tests)
  dry-run  records each request and its token estimate, returns no answer
  off      no model calls; LLM states produce nothing
"""
from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from pipeline.config import MODEL_CACHE_VERSION, PROMPT_DIR, RunConfig, model_request_identity, sha256_file, sha256_text, stable_json

PLACEHOLDER = re.compile(r"\{([a-z][a-z0-9_]*)\}")


class BudgetExceeded(Exception):
    pass


class LLMError(Exception):
    pass


class ContextTooLarge(LLMError):
    """The rendered user message exceeds max_context_chars; split the input."""


# The client waits for the complete answer; a reasoning model may use the whole output
# allowance before it answers. The slowest observed rate decides the wait: below it a call is
# treated as hung.
MIN_OUTPUT_TOKENS_PER_SECOND = 40
MIN_TIMEOUT_SECONDS = 180


def endpoint_timeout(max_output: int) -> float:
    return max(MIN_TIMEOUT_SECONDS, max_output / MIN_OUTPUT_TOKENS_PER_SECOND)


# The builder's model answers without a reasoning phase. With reasoning, a model can reason
# until the output limit and return no content; without it the same prompts answer in seconds.
REASONING_OFF = {"thinking": False}


class AnswerTruncated(LLMError):
    """The answer reached the output limit before its JSON was complete; a smaller input may fit."""


class LLMConfigError(LLMError):
    """The endpoint rejects the configuration itself (unknown model, missing rights); every
    further call would fail the same way, so the run stops before anything is published."""


class QuotaExhausted(LLMConfigError):
    """The endpoint's daily request quota or spend budget is used up. Every further call would
    fail until it resets, so the run stops instead of skipping units: a bundle built on with
    skipped model steps would be incomplete. The same command later resumes from the cache."""


QUOTA_SIGNS = ("quota", "exceededbudget", "over budget")


class ReplayMissing(LLMConfigError):
    """A replay met a request that the recorded answers do not hold: the code, prompts, data or
    answers differ from the published build. Every later database would miss too, so the run
    stops; nothing is asked of a model."""


class EndpointUnavailable(LLMConfigError):
    """The endpoint (or the proxy in front of it) stays unreachable or keeps timing out after
    every retry. A bundle built on with these model steps skipped would be incomplete, so the run
    stops like on an exhausted quota; the same command later resumes from the cache."""


# Waits between retries of a transient failure: a proxy timeout, a 5xx, a refused connection.
# Together about eight minutes, enough for the short outages the KIT proxy has had.
RETRY_WAITS = (5, 15, 45, 120, 300)
# The KIT proxy reports a timeout towards the model server as HTTP 400 "Timeout connecting to
# server"; such a 400 is transient, unlike a 400 about the request.
TRANSIENT_SIGNS = ("timeout", "timed out", "connecting to server", "temporarily unavailable", "bad gateway")


def transient(code: int, detail: str) -> bool:
    """Is this HTTP failure worth retrying, because it says nothing about the request?"""
    if code in (429, 500, 502, 503, 504):
        return True
    return code in (400, 408) and any(sign in detail.lower() for sign in TRANSIENT_SIGNS)


class PromptError(Exception):
    pass


def load_prompt(name: str) -> tuple[str, str]:
    path = PROMPT_DIR / f"{name}.md"
    if not path.is_file():
        raise PromptError(f"missing prompt file {path}")
    return path.read_text(encoding="utf-8"), sha256_file(path)


def fill(template: str, fields: dict[str, Any]) -> str:
    """Replaces every {name}. All placeholders must be supplied, and every supplied
    field must be used, so prompt files and code cannot drift apart silently."""
    needed = set(PLACEHOLDER.findall(template))
    missing = needed - fields.keys()
    unused = fields.keys() - needed
    if missing or unused:
        raise PromptError(f"placeholder mismatch: missing={sorted(missing)} unused={sorted(unused)}")

    def render(value: Any) -> str:
        if isinstance(value, str):
            return value
        return json.dumps(value, ensure_ascii=False, indent=1, default=str)

    return PLACEHOLDER.sub(lambda m: render(fields[m.group(1)]), template)


def estimate_tokens(text: str) -> int:
    return max(1, len(text) // 4)


def parse_json_object(text: str) -> dict[str, Any]:
    text = text.strip()
    if text.startswith("```"):
        text = re.sub(r"^```[a-zA-Z]*\s*", "", text)
        text = re.sub(r"\s*```$", "", text)
    try:
        value = json.loads(text)
    except json.JSONDecodeError:
        start, end = text.find("{"), text.rfind("}")
        if start < 0 or end <= start:
            raise LLMError("answer contains no JSON object")
        value = json.loads(text[start:end + 1])
    if not isinstance(value, dict):
        raise LLMError("answer is not a JSON object")
    return value


@dataclass
class Usage:
    calls: int = 0
    tokens: int = 0
    cache_hits: int = 0
    started: float = field(default_factory=time.time)

    def counts(self) -> dict[str, int]:
        return {"calls": self.calls, "tokens": self.tokens, "cacheHits": self.cache_hits}

    def delta(self, before: dict[str, int]) -> dict[str, int]:
        return {k: v - before[k] for k, v in self.counts().items()}


class LLMClient:
    def __init__(self, cfg: RunConfig):
        self.cfg = cfg
        self.last_response: dict[str, Any] = {}  # usage details of the latest endpoint answer
        self.cache_dir = cfg.work_dir / "llm-cache" / f"v{MODEL_CACHE_VERSION}"
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self.usage_file = cfg.work_dir / "usage.json"
        self.run_usage = self._load_usage(self.usage_file)  # a resumed run keeps counting
        self.run_start_usage = self.run_usage.counts()
        self.db_usage_file: Path | None = None
        self.db_usage = Usage()
        self.db_start_usage = self.db_usage.counts()
        self.trace_dir: Path | None = None
        self.temperature_supported = True
        self.json_mode_supported = True
        self.reasoning_switch_supported = True
        self.system_prompt, self.system_hash = load_prompt("system")

    # -- per database -------------------------------------------------------------
    def start_database(self, trace_dir: Path) -> None:
        """Per-database usage lives next to that database's work files and survives resumes."""
        self.trace_dir = trace_dir
        trace_dir.mkdir(parents=True, exist_ok=True)
        self.db_usage_file = trace_dir.parent / "usage.json"
        self.db_usage = self._load_usage(self.db_usage_file)
        self.db_start_usage = self.db_usage.counts()

    @staticmethod
    def _load_usage(path: Path) -> Usage:
        if not path.exists():
            return Usage()
        saved = json.loads(path.read_text(encoding="utf-8"))
        return Usage(calls=saved["calls"], tokens=saved["tokens"], cache_hits=saved["cacheHits"],
                     started=time.time() - saved["seconds"])

    @staticmethod
    def _save_usage(path: Path, usage: Usage) -> None:
        path.write_text(json.dumps({"calls": usage.calls, "tokens": usage.tokens, "cacheHits": usage.cache_hits,
                                    "seconds": time.time() - usage.started}), encoding="utf-8")

    # -- budget --------------------------------------------------------------------
    def _check_budget(self, input_tokens: int) -> int:
        """Reserves the input estimate plus an output allowance; returns that allowance."""
        b = self.cfg.budget
        if self.run_usage.calls + 1 > b.max_calls_run or self.db_usage.calls + 1 > b.max_calls_db:
            raise BudgetExceeded("call budget exhausted")
        if time.time() - self.run_usage.started > b.max_seconds_run:
            raise BudgetExceeded("time budget exhausted")
        remaining = min(b.max_tokens_run - self.run_usage.tokens, b.max_tokens_db - self.db_usage.tokens) - input_tokens
        # Reserve the configured cap in full. Quietly shrinking it would change the
        # generation request as a function of prior usage and break cache replay.
        if remaining < b.max_output_tokens:
            raise BudgetExceeded("token budget exhausted")
        return b.max_output_tokens

    def save_usage(self) -> None:
        self._save_usage(self.usage_file, self.run_usage)
        if self.db_usage_file is not None:
            self._save_usage(self.db_usage_file, self.db_usage)

    def _charge(self, tokens: int) -> None:
        for usage in (self.run_usage, self.db_usage):
            usage.calls += 1
            usage.tokens += tokens
        self.save_usage()

    # -- main entry ----------------------------------------------------------------
    def ask(self, prompt: str, fields: dict[str, Any], *, feedback: dict[str, Any] | None = None,
            fake_answer: dict[str, Any] | None = None, attempt: int = 0) -> dict[str, Any] | None:
        """Return a JSON answer, or None in dry-run/off mode. A numbered attempt has its own
        cache entry, so retry responses remain independently available on replay."""
        if self.cfg.llm_mode == "off":
            return None
        template, prompt_hash = load_prompt(prompt)
        user = fill(template, fields)
        if feedback:
            repair, _ = load_prompt("repair_feedback")
            user = user + "\n\n" + fill(repair, {"previous_answer": feedback["previous_answer"],
                                                 "findings": feedback["findings"]})
        if len(user) > self.cfg.limits.max_context_chars:
            raise ContextTooLarge(f"{prompt}: context of {len(user)} characters exceeds the limit; split the input")
        request = {**model_request_identity(self.cfg), "system": self.system_prompt, "user": user,
                   "prompt": prompt, "prompt_hash": prompt_hash,
                   "system_hash": self.system_hash, "attempt": attempt}
        key = sha256_text(stable_json(request))
        cached = self.cache_dir / f"{key}.json"
        if cached.exists():
            record = json.loads(cached.read_text(encoding="utf-8"))
            if record.get("request") != request or not isinstance(record.get("answer"), dict):
                raise LLMError(f"invalid cache entry: {key}")
            self.run_usage.cache_hits += 1
            self.db_usage.cache_hits += 1
            effective = record["effectiveGeneration"]
            self.temperature_supported &= effective["temperature"] is not None
            self.json_mode_supported &= effective["response_format"] is not None
            self.reasoning_switch_supported &= effective.get("chat_template_kwargs") is not None
            self.save_usage()
            self._trace(prompt, key, {**record, "cacheHit": True})
            return record["answer"]
        if self.cfg.llm_mode == "replay":
            raise ReplayMissing(f"replay: no recorded answer for this {prompt} request ({key[:16]}) under "
                                f"{self.cache_dir}; the recorded answers do not belong to this method and data")
        estimate = estimate_tokens(self.system_prompt + user)
        if self.cfg.llm_mode == "dry-run":
            self._trace(prompt, key, {"request": request, "estimated_input_tokens": estimate})
            self._charge(0)
            return None
        allowance = self._check_budget(estimate)
        if self.cfg.llm_mode == "fake":
            answer = fake_answer if fake_answer is not None else {}
            tokens = estimate
            finish = "fake"
            response = {}
            self._charge(tokens)
        else:
            self.last_response = {}
            content, tokens, finish = self._call_endpoint(request, allowance)
            self._charge(tokens)  # every received response counts, parseable or not
            response = self.last_response
            if finish == "length":
                # kept for diagnosis beside the cache, never read as an answer
                (self.cache_dir / "cut").mkdir(exist_ok=True)
                (self.cache_dir / "cut" / f"{key}-{len(list((self.cache_dir / 'cut').glob(key + '*')))}.json").write_text(json.dumps(
                    {"request": request, "finishReason": finish, "response": response,
                     "contentTail": content[-2000:]}, ensure_ascii=False, indent=1), encoding="utf-8")
                spent = ", ".join(f"{response[k]} {k[:-6].lower()} tokens"
                                  for k in ("completionTokens", "reasoningTokens") if response.get(k) is not None)
                raise AnswerTruncated(f"answer cut at the output limit of {allowance} tokens "
                                      f"({len(content)} characters received{'; ' + spent if spent else ''})")
            try:
                answer = parse_json_object(content)
            except (LLMError, json.JSONDecodeError) as exc:
                raise LLMError(f"{exc}; finish reason {finish}, {len(content)} characters received") from None
        record = {"request": request, "answer": answer, "tokens": tokens, "finishReason": finish,
                  "response": response,
                  "effectiveGeneration": {"max_tokens": allowance,
                                          "temperature": 0 if self.temperature_supported else None,
                                          "response_format": {"type": "json_object"} if self.json_mode_supported else None,
                                          "chat_template_kwargs": REASONING_OFF if self.reasoning_switch_supported else None}}
        temporary = cached.with_suffix(".tmp")
        temporary.write_text(json.dumps(record, ensure_ascii=False, indent=1), encoding="utf-8")
        temporary.replace(cached)
        self._trace(prompt, key, {**record, "cacheHit": False})
        return answer

    def _trace(self, prompt: str, key: str, payload: dict[str, Any]) -> None:
        if self.trace_dir is None:
            return
        (self.trace_dir / f"{prompt}-{key[:16]}.json").write_text(
            json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")

    def _call_endpoint(self, request: dict[str, Any], max_output: int) -> tuple[str, int, str]:
        """Sends temperature 0 and JSON mode where the endpoint accepts them; a model that
        rejects one is called without it for the rest of the run (recorded per response)."""
        url = self.cfg.base_url.rstrip("/") + "/chat/completions"
        body: dict[str, Any] = {
            "model": request["model"],
            "messages": [{"role": "system", "content": request["system"]},
                         {"role": "user", "content": request["user"]}],
            "max_tokens": max_output,
        }
        failures = 0
        for _ in range(4 + len(RETRY_WAITS) + 1):
            if self.temperature_supported:
                body["temperature"] = 0
            else:
                body.pop("temperature", None)
            if self.json_mode_supported:
                body["response_format"] = {"type": "json_object"}
            else:
                body.pop("response_format", None)
            if self.reasoning_switch_supported:
                body["chat_template_kwargs"] = REASONING_OFF
            else:
                body.pop("chat_template_kwargs", None)
            data = json.dumps(body).encode("utf-8")
            req = urllib.request.Request(url, data=data, method="POST", headers={
                "Content-Type": "application/json", "Authorization": f"Bearer {self.cfg.api_key}"})
            try:
                started = time.time()
                with urllib.request.urlopen(req, timeout=endpoint_timeout(max_output)) as resp:
                    payload = json.loads(resp.read().decode("utf-8"))
            except urllib.error.HTTPError as exc:
                with exc:
                    detail = exc.read().decode("utf-8", errors="replace")[:500]
                if exc.code == 400 and "temperature" in detail and self.temperature_supported:
                    self.temperature_supported = False
                    continue
                if exc.code == 400 and "chat_template_kwargs" in detail and self.reasoning_switch_supported:
                    self.reasoning_switch_supported = False
                    continue
                if exc.code == 400 and "response_format" in detail and self.json_mode_supported:
                    self.json_mode_supported = False
                    continue
                if exc.code in (402, 422, 429) and any(sign in detail.lower() for sign in QUOTA_SIGNS):
                    # the message may name the account: keep only the status for the report
                    raise QuotaExhausted(f"endpoint quota or spend budget exhausted (HTTP {exc.code}); "
                                         "run the same command again once it resets") from None
                if transient(exc.code, detail):
                    if failures < len(RETRY_WAITS):
                        time.sleep(RETRY_WAITS[failures])
                        failures += 1
                        continue
                    raise EndpointUnavailable(f"endpoint keeps failing (HTTP {exc.code}: {detail[:200]}); "
                                              "run the same command again once it answers") from None
                if exc.code in (401, 403, 404) or (exc.code == 400 and "model" in detail.lower()):
                    raise LLMConfigError(f"endpoint rejects the configuration ({exc.code}): {detail}") from None
                raise LLMError(f"endpoint error {exc.code}: {detail}") from None
            except (urllib.error.URLError, TimeoutError, ConnectionError) as exc:
                if failures < len(RETRY_WAITS):
                    time.sleep(RETRY_WAITS[failures])
                    failures += 1
                    continue
                raise EndpointUnavailable(f"endpoint not reachable: {exc}; "
                                          "run the same command again once it answers") from None
            usage = payload.get("usage") or {}
            try:
                content = payload["choices"][0]["message"]["content"] or ""
            except (KeyError, IndexError, TypeError):
                content = ""
            try:
                finish = str(payload["choices"][0].get("finish_reason") or "")
            except (KeyError, IndexError, TypeError, AttributeError):
                finish = ""
            tokens = int(usage.get("total_tokens") or estimate_tokens(request["system"] + request["user"] + content))
            # what the answer cost: a reasoning model spends part of the output allowance on
            # reasoning that is not part of the content
            details = usage.get("completion_tokens_details") or {}
            try:
                message = payload["choices"][0]["message"]
                reasoning = message.get("reasoning_content") or message.get("reasoning") or ""
            except (KeyError, IndexError, TypeError, AttributeError):
                reasoning = ""
            reasoning_chars = len(reasoning)
            self.last_response = {"promptTokens": usage.get("prompt_tokens"),
                                  "completionTokens": usage.get("completion_tokens"),
                                  "reasoningTokens": details.get("reasoning_tokens"),
                                  "reasoningChars": reasoning_chars, "contentChars": len(content),
                                  "seconds": round(time.time() - started, 1)}
            if finish == "length":
                self.last_response["reasoningTail"] = reasoning[-3000:]
            return content, tokens, finish
        raise LLMError("endpoint retries exhausted")
