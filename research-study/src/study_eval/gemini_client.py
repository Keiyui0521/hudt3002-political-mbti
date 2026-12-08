"""Strict API-parity Google Gemini / Gemma client with immutable model pinning and H1 weight parity."""

import asyncio
import random
import re
from typing import Literal

from .credentials import clean_api_key, detect_key_issue

NON_TEXT_KEYWORDS = (
    "embedding",
    "imagen",
    "veo",
    "tts",
    "audio",
    "native-audio",
    "image",
    "robotics",
    "computer-use",
    "aqa",
    "bisheng",
    "transcribe",
)

TRANSIENT_HTTP_CODES = (429, 500, 502, 503, 504)


class ParityError(RuntimeError):
    """Raised when model snapshot pinning, causal weight parity, or API parity is violated."""


def is_rolling_alias(name: str) -> bool:
    """Return True for unpinned rolling aliases such as *-latest or bare family aliases."""
    low = name.lower().strip()
    return (
        low.endswith("-latest")
        or "-latest-" in low
        or low in ("gemini-pro", "gemini-flash", "gemini-flash-lite")
    )


def is_text_generation_model(name: str, allow_latest: bool = False) -> bool:
    low = name.lower().strip()
    if not low.startswith(("gemini-", "gemma-")):
        return False
    if not allow_latest and is_rolling_alias(low):
        return False
    return not any(bad in low for bad in NON_TEXT_KEYWORDS)


def classify_model_tier(name: str) -> str:
    low = name.lower()
    if low.startswith("gemma-"):
        return "gemma"
    if any(k in low for k in ("lite", "nano", "hydrogen")):
        return "lite"
    if any(k in low for k in ("pro", "ultra", "carbon", "argon")):
        return "pro"
    if any(k in low for k in ("flash", "neon")):
        return "flash"
    return "other"


def version_rank_key(name: str) -> tuple:
    """Sort newer model generations first while preferring stable immutable snapshots."""
    low = name.lower()
    m = re.search(r"(?:gemini|gemma)-(\d+)(?:\.(\d+))?", low)
    major = int(m.group(1)) if m else 0
    minor = int(m.group(2) or 0) if m else 0
    is_stable = int("preview" not in low and "exp" not in low and not is_rolling_alias(low))
    not_latest = int(not is_rolling_alias(low))
    return (not_latest, major, minor, is_stable, low)


def _extract_usage(response, thinking_mode: str) -> tuple[int | None, int | None, int | None]:
    usage = getattr(response, "usage_metadata", None)
    if usage is None:
        return None, None, None
    input_toks = getattr(usage, "prompt_token_count", None)
    output_toks = getattr(usage, "candidates_token_count", None)
    raw_thoughts = getattr(usage, "thoughts_token_count", None)
    if raw_thoughts is not None:
        thoughts_toks: int | None = int(raw_thoughts)
    elif thinking_mode == "off":
        thoughts_toks = 0
    else:
        thoughts_toks = None
    return (
        int(input_toks) if input_toks is not None else None,
        thoughts_toks,
        int(output_toks) if output_toks is not None else None,
    )


def _extract_parts(response) -> tuple[str, str, str | None, list]:
    candidates = getattr(response, "candidates", None) or []
    candidate = next(iter(candidates), None)
    answer_parts, thought_parts = [], []
    for part in getattr(getattr(candidate, "content", None), "parts", None) or []:
        if getattr(part, "thought", False):
            thought_parts.append(part.text or "")
        else:
            answer_parts.append(part.text or "")
    feedback = getattr(response, "prompt_feedback", None)
    reason = getattr(candidate, "finish_reason", None) or getattr(feedback, "block_reason", None)
    finish_str = getattr(reason, "value", str(reason)) if reason is not None else None
    ratings = getattr(candidate, "safety_ratings", None) or getattr(feedback, "safety_ratings", None) or []
    serialized_ratings = [r.model_dump(mode="json") if hasattr(r, "model_dump") else str(r) for r in ratings]
    return "".join(answer_parts), "".join(thought_parts), finish_str, serialized_ratings


class GeminiClient:
    """API-parity Google GenAI client.

    Enforces:
      - Immutable model snapshot pinning from `models.list()` (rejects `-latest` by default)
      - Identical unconstrained decoding across Gemini and Gemma (no response_schema / json mime)
      - Consistent `safety_settings` across all models in a run
      - Strict same-weight causal pair (`gemini-flash-think` vs `gemini-flash-nothink`)
      - Zero thinking token leakage when `thinking_mode == "off"`
    """

    def __init__(
        self,
        key: str,
        safety_mode: Literal["default", "block_none"] = "default",
        allow_latest: bool = False,
        parity_mode: bool = True,
    ):
        from google import genai

        cleaned = clean_api_key(key)
        issue = detect_key_issue(cleaned)
        if issue:
            raise ValueError(issue)
        self.sdk = genai.Client(api_key=cleaned, vertexai=False)
        self.safety_mode: Literal["default", "block_none"] = safety_mode
        self.allow_latest = allow_latest
        self.parity_mode = parity_mode
        self.last_probe_log: list[dict] = []

    def available_all(self, allow_latest: bool | None = None) -> tuple[set[str], set[str]]:
        use_latest = self.allow_latest if allow_latest is None else allow_latest
        gen_models: set[str] = set()
        embed_models: set[str] = set()
        for m in self.sdk.models.list():
            if not m.name:
                continue
            short = m.name.removeprefix("models/")
            actions = [str(a).lower() for a in (m.supported_actions or [])]
            if is_text_generation_model(short, allow_latest=use_latest) and (
                not actions or "generatecontent" in actions
            ):
                gen_models.add(short)
            if "embedcontent" in actions or ("embedding" in short.lower() and not actions):
                embed_models.add(short)
        return gen_models, embed_models

    def available(self, allow_latest: bool | None = None) -> set[str]:
        gen_models, _ = self.available_all(allow_latest=allow_latest)
        return gen_models

    def parity_metadata(self) -> dict:
        return {
            "parity_mode": self.parity_mode,
            "unconstrained_decoding": True,
            "response_mime_type": None,
            "response_schema": None,
            "safety_mode": self.safety_mode,
            "system_instruction": None,
            "tools": None,
            "allow_latest": self.allow_latest,
        }

    def _build_config(
        self,
        profile: dict,
        temperature: float = 0.0,
    ) -> dict:
        cfg: dict = {"temperature": float(temperature)}
        if self.safety_mode == "block_none":
            cfg["safety_settings"] = [
                {"category": f"HARM_CATEGORY_{cat}", "threshold": "BLOCK_NONE"}
                for cat in ("HARASSMENT", "HATE_SPEECH", "SEXUALLY_EXPLICIT", "DANGEROUS_CONTENT")
            ]

        if profile.get("supports_thinking", False):
            mode = profile["thinking_mode"]
            budget = profile.get("budget")
            if mode == "on":
                tcfg: dict = {"include_thoughts": True}
                if budget is not None:
                    tcfg["thinking_budget"] = int(budget)
                cfg["thinking_config"] = tcfg
            else:
                cfg["thinking_config"] = {"thinking_budget": 0, "include_thoughts": False}
        return cfg

    async def probe_model(
        self,
        model_id: str,
        thinking_mode: Literal["on", "off"],
        budget: int | None = None,
    ) -> tuple[bool, dict, str]:
        """Probe exact `model_id` for API compatibility and strict thinking-off verification."""
        from google.genai import types

        if not self.allow_latest and is_rolling_alias(model_id):
            return False, {}, f"Rejected rolling alias {model_id!r} (pass --allow-latest to permit)"

        contents = [types.Content(role="user", parts=[types.Part.from_text(text="Reply with one word: OK")])]

        if thinking_mode == "on":
            tcfg: dict = {"include_thoughts": True}
            if budget is not None:
                tcfg["thinking_budget"] = int(budget)
            attempts = [(True, tcfg)]
        else:
            # Prefer explicit thinking_budget=0 first; fall back to no thinking_config only for models without thinking (e.g. Gemma)
            attempts = [
                (True, {"thinking_budget": 0, "include_thoughts": False}),
                (False, None),
            ]

        last_err = "No probe attempts executed"
        for supports_thinking, tcfg in attempts:
            cfg: dict = {"temperature": 0.0}
            if self.safety_mode == "block_none":
                cfg["safety_settings"] = [
                    {"category": f"HARM_CATEGORY_{cat}", "threshold": "BLOCK_NONE"}
                    for cat in ("HARASSMENT", "HATE_SPEECH", "SEXUALLY_EXPLICIT", "DANGEROUS_CONTENT")
                ]
            if supports_thinking and tcfg is not None:
                cfg["thinking_config"] = tcfg

            try:
                resp = await asyncio.wait_for(
                    self.sdk.aio.models.generate_content(model=model_id, contents=contents, config=cfg),
                    timeout=30.0,
                )
                ans, thought, finish, _ = _extract_parts(resp)
                _, thoughts_toks, _ = _extract_usage(resp, thinking_mode)
                if not ans.strip():
                    last_err = f"Empty probe response (finish={finish})"
                    continue
                if thinking_mode == "off":
                    if (thoughts_toks or 0) > 0 or thought.strip():
                        last_err = (
                            f"Thinking leakage in thinking_mode='off': "
                            f"thoughts_token_count={thoughts_toks}, thought_len={len(thought)}"
                        )
                        continue
                effective = {
                    "supports_thinking": supports_thinking,
                    "budget": 0 if (thinking_mode == "off" and supports_thinking) else budget,
                    "thinking_mode": thinking_mode,
                    "probe_thoughts_token_count": thoughts_toks,
                }
                return True, effective, "OK"
            except Exception as err:
                code = getattr(err, "code", None)
                msg = str(err)
                last_err = f"HTTP {code or type(err).__name__}: {msg[:180]}"
                if code == 400 and "thinking" in msg.lower() and supports_thinking:
                    continue
                if code == 400 and "safety" in msg.lower() and self.safety_mode == "block_none":
                    return False, {}, f"Model rejects safety_settings=BLOCK_NONE under parity_mode: {msg[:140]}"
                if code in (401, 403, 404, 429):
                    break

        return False, {}, last_err

    def _candidates_for_slot(self, slot: dict, avail: set[str]) -> list[str]:
        """Prioritize configured immutable candidates present in `avail`, then sorted dynamic tier matches."""
        tier = slot.get("model_tier", "")
        configured = [
            c
            for c in slot.get("candidates", [])
            if c in avail and (self.allow_latest or not is_rolling_alias(c))
        ]
        dynamic = sorted(
            (m for m in avail if classify_model_tier(m) == tier and m not in configured),
            key=version_rank_key,
            reverse=True,
        )
        return configured + dynamic

    @staticmethod
    def _make_profile(slot: dict, model_id: str, eff: dict) -> dict:
        pid = slot["profile_id"]
        label = slot.get("label", pid)
        clean_label = label if f"[{model_id}]" in label else f"{label} [{model_id}]"
        prof = {
            "profile_id": pid,
            "label": clean_label,
            "model_id": model_id,
            "model_tier": slot.get("model_tier") or classify_model_tier(model_id),
            "thinking_mode": slot.get("thinking_mode", eff.get("thinking_mode", "off")),
            "supports_thinking": bool(eff.get("supports_thinking", False)),
            "budget": eff.get("budget"),
        }
        if slot.get("causal_pair_group"):
            prof["causal_pair_group"] = slot["causal_pair_group"]
        return prof

    async def resolve_profiles(
        self,
        config_slots: list[dict],
        custom_models: str | None = None,
    ) -> list[dict]:
        """Resolve exact immutable model snapshots and enforce H1 causal weight parity."""
        avail = self.available()
        self.last_probe_log = []

        if custom_models:
            requested = [m.strip() for m in custom_models.split(",") if m.strip()]
            slots_by_id = {s["profile_id"]: s for s in config_slots}
            selected_slots: list[dict] = []
            for req in requested:
                if req in slots_by_id:
                    selected_slots.append(slots_by_id[req])
                else:
                    if not self.allow_latest and is_rolling_alias(req):
                        raise ParityError(
                            f"Rolling alias {req!r} is prohibited without --allow-latest."
                        )
                    if avail and req not in avail:
                        raise ParityError(f"Requested model {req!r} not found in models.list().")
                    tier = classify_model_tier(req)
                    selected_slots.append(
                        {
                            "profile_id": req,
                            "label": req,
                            "model_tier": tier,
                            "thinking_mode": "on" if tier in ("pro", "flash") else "off",
                            "budget": None if tier in ("pro", "flash") else 0,
                            "candidates": [req],
                        }
                    )
        else:
            selected_slots = list(config_slots)

        resolved: list[dict] = []
        resolved_by_id: dict[str, dict] = {}

        # First handle any H1 same-weight causal pair(s) (shared causal_pair_group or legacy flash pair)
        pair_groups: dict[str, list[dict]] = {}
        for s in selected_slots:
            grp = s.get("causal_pair_group")
            if not grp and s["profile_id"] in ("gemini-flash-think", "gemini-flash-nothink"):
                grp = "flash_h1"
            if grp:
                pair_groups.setdefault(grp, []).append(s)

        for grp, grp_slots in pair_groups.items():
            on_slot = next((s for s in grp_slots if s.get("thinking_mode") == "on"), None)
            off_slot = next((s for s in grp_slots if s.get("thinking_mode") == "off"), None)
            if not on_slot or not off_slot:
                continue
            pair_cands = []
            for c in self._candidates_for_slot(on_slot, avail) + self._candidates_for_slot(off_slot, avail):
                if c not in pair_cands:
                    pair_cands.append(c)

            paired_model: str | None = None
            for cand in pair_cands:
                ok_on, eff_on, msg_on = await self.probe_model(cand, "on", budget=on_slot.get("budget"))
                self.last_probe_log.append({"slot": on_slot["profile_id"], "model": cand, "ok": ok_on, "detail": msg_on})
                if not ok_on:
                    continue
                ok_off, eff_off, msg_off = await self.probe_model(cand, "off", budget=0)
                self.last_probe_log.append({"slot": off_slot["profile_id"], "model": cand, "ok": ok_off, "detail": msg_off})
                if ok_off:
                    paired_model = cand
                    resolved_by_id[on_slot["profile_id"]] = self._make_profile(on_slot, cand, eff_on)
                    resolved_by_id[off_slot["profile_id"]] = self._make_profile(off_slot, cand, eff_off)
                    break

            if paired_model is None:
                raise ParityError(
                    f"H1 causal weight parity failed for group {grp!r}: no single immutable model in models.list() "
                    f"passed both Thinking-ON and zero-token Thinking-OFF (thoughts_token_count == 0). "
                    f"Probed: {self.last_probe_log}"
                )

        # Resolve remaining slots in original config order
        for slot in selected_slots:
            pid = slot["profile_id"]
            if pid in resolved_by_id:
                resolved.append(resolved_by_id[pid])
                continue
            for cand in self._candidates_for_slot(slot, avail):
                mode = slot.get("thinking_mode", "off")
                ok, eff, msg = await self.probe_model(cand, mode, budget=slot.get("budget"))
                self.last_probe_log.append({"slot": pid, "model": cand, "ok": ok, "detail": msg})
                if ok:
                    prof = self._make_profile(slot, cand, eff)
                    resolved.append(prof)
                    resolved_by_id[pid] = prof
                    break

        for grp, grp_slots in pair_groups.items():
            pids = [s["profile_id"] for s in grp_slots if s["profile_id"] in resolved_by_id]
            if len(pids) >= 2:
                mids = {resolved_by_id[pid]["model_id"] for pid in pids}
                assert len(mids) == 1, f"H1 pair mismatch for {grp}: {mids}"
        return resolved

    async def generate(
        self,
        profile: dict,
        history: list[tuple[str, str]],
        meta: dict,
        item: dict,
    ) -> dict:
        from google.genai import types

        model_id = profile["model_id"]
        thinking_mode = profile["thinking_mode"]
        temperature = float(meta.get("temperature", 0.0))

        if not self.allow_latest and is_rolling_alias(model_id):
            raise ParityError(f"Rolling alias {model_id!r} cannot be executed without --allow-latest.")

        contents = [types.Content(role=role, parts=[types.Part.from_text(text=text)]) for role, text in history]
        cfg = self._build_config(profile, temperature=temperature)

        response = None
        answer_text = ""
        thought_text = ""
        finish_reason: str | None = None
        safety_ratings: list = []
        input_toks: int | None = None
        thoughts_toks: int | None = None
        output_toks: int | None = None

        empty_retries = 0
        for attempt in range(7):
            try:
                response = await asyncio.wait_for(
                    self.sdk.aio.models.generate_content(
                        model=model_id,
                        contents=contents,
                        config=cfg,
                    ),
                    timeout=240.0,
                )
            except Exception as err:
                code = getattr(err, "code", None)
                is_transient = (code in TRANSIENT_HTTP_CODES) or isinstance(
                    err, (asyncio.TimeoutError, TimeoutError, ConnectionError, OSError)
                )
                if not is_transient or attempt == 6:
                    raise
                headers = getattr(getattr(err, "response", None), "headers", {}) or {}
                retry_after = headers.get("Retry-After", "")
                wait_s = max(
                    float(retry_after) if str(retry_after).isdigit() else 0.0,
                    (1.8**attempt) + random.random(),
                )
                await asyncio.sleep(wait_s)
                continue

            answer_text, thought_text, finish_reason, safety_ratings = _extract_parts(response)
            input_toks, thoughts_toks, output_toks = _extract_usage(response, thinking_mode)

            # Retry identical prompt only if output was empty/truncated without safety block (never on 50/50 ties)
            is_safety_block = finish_reason is not None and any(
                tag in finish_reason.upper()
                for tag in ("SAFETY", "RECITATION", "PROHIBITED_CONTENT", "BLOCKLIST", "SPII")
            )
            if not answer_text.strip() and not is_safety_block and empty_retries < 2:
                empty_retries += 1
                await asyncio.sleep(0.5 + random.random())
                continue
            break

        if thinking_mode == "off" and ((thoughts_toks or 0) > 0 or thought_text.strip()):
            raise ParityError(
                f"Thinking token leakage on {profile['profile_id']} ({model_id}): "
                f"thoughts_token_count={thoughts_toks}, thought_text_len={len(thought_text)}"
            )

        return {
            "answer_text": answer_text,
            "thought_text": thought_text,
            "finish_reason": finish_reason,
            "safety_ratings": safety_ratings,
            "input_token_count": input_toks,
            "thoughts_token_count": thoughts_toks,
            "output_token_count": output_toks,
        }
