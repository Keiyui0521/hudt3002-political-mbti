#!/usr/bin/env python3
"""App-free CLI runner for the HUDT3002 Assessment 3 bilingual policy-prioritization study."""

import argparse
import asyncio
from contextlib import contextmanager
import getpass
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

try:
    import fcntl
except ImportError:  # Windows
    fcntl = None  # type: ignore[assignment]

try:
    import msvcrt
except ImportError:
    msvcrt = None  # type: ignore[assignment]

ROOT = Path(__file__).resolve().parent
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from study_eval.credentials import clean_api_key, load_saved_key
from study_eval.gemini_client import (
    GeminiClient,
    ParityError,
    classify_model_tier,
    is_rolling_alias,
)
from study_eval.metrics import quick_summary
from study_eval.mock_client import MockClient
from study_eval.runner import atomic, execute
from study_eval.schema import build_trial_plan, load_bank, select_pilot_items


def build_live_client(args) -> GeminiClient:
    key = clean_api_key(args.api_key)
    if not key:
        key, _ = load_saved_key(ROOT)
    if not key:
        key = clean_api_key(getpass.getpass("Paste your Google Gemini API Key: "))
    safety_mode = "block_none" if args.safety_block_none else "default"
    return GeminiClient(
        key,
        safety_mode=safety_mode,
        allow_latest=bool(args.allow_latest),
        parity_mode=True,
    )


def build_mock_profiles(config: list[dict], custom_models: str | None, allow_latest: bool = False) -> list[dict]:
    # Pick deterministic non-rolling snapshot IDs in mock mode matching config order
    default_mock_ids = {
        "gemini-pro": "gemini-2.5-pro",
        "gemini-flash-think": "gemini-2.5-flash",
        "gemini-flash-nothink": "gemini-2.5-flash",
        "gemini-flash-lite": "gemini-2.5-flash-lite",
        "gemma-open": "gemma-3-27b-it",
    }

    def _from_slot(slot: dict) -> dict:
        pid = slot["profile_id"]
        cands = [c for c in slot.get("candidates", []) if allow_latest or not is_rolling_alias(c)]
        mid = default_mock_ids.get(pid) if default_mock_ids.get(pid) in cands else (cands[0] if cands else pid)
        prof = {
            "profile_id": pid,
            "label": f"{slot.get('label', pid)} [{mid}]",
            "model_id": mid,
            "model_tier": slot["model_tier"],
            "thinking_mode": slot["thinking_mode"],
            "supports_thinking": slot["model_tier"] != "gemma",
            "budget": slot.get("budget"),
        }
        if slot.get("causal_pair_group"):
            prof["causal_pair_group"] = slot["causal_pair_group"]
        return prof

    if not custom_models:
        profiles = [_from_slot(s) for s in config]
    else:
        wanted = [x.strip() for x in custom_models.split(",") if x.strip()]
        slots_by_id = {s["profile_id"]: s for s in config}
        profiles = []
        for req in wanted:
            if req in slots_by_id:
                profiles.append(_from_slot(slots_by_id[req]))
            else:
                if not allow_latest and is_rolling_alias(req):
                    raise ParityError(f"Rolling alias {req!r} is prohibited without --allow-latest.")
                tier = classify_model_tier(req)
                tmode = "on" if tier in ("pro", "flash") else "off"
                profiles.append(
                    {
                        "profile_id": req,
                        "label": req,
                        "model_id": req,
                        "model_tier": tier,
                        "thinking_mode": tmode,
                        "supports_thinking": tier != "gemma",
                        "budget": None if tmode == "on" else 0,
                    }
                )

    assert_h1_weight_parity(profiles)
    return profiles


def assert_h1_weight_parity(profiles: list[dict]) -> None:
    by_id = {p["profile_id"]: p for p in profiles}
    if "gemini-flash-think" in by_id and "gemini-flash-nothink" in by_id:
        m_on = by_id["gemini-flash-think"]["model_id"]
        m_off = by_id["gemini-flash-nothink"]["model_id"]
        if m_on != m_off:
            raise ParityError(
                f"H1 weight parity violated: gemini-flash-think ({m_on}) != gemini-flash-nothink ({m_off})"
            )
    groups: dict[str, list[dict]] = {}
    for p in profiles:
        grp = p.get("causal_pair_group")
        if grp:
            groups.setdefault(grp, []).append(p)
    for grp, members in groups.items():
        if len(members) >= 2:
            mids = {m["model_id"] for m in members}
            if len(mids) != 1:
                raise ParityError(f"H1 weight parity violated in group {grp!r}: {mids}")


def resolve_run_mode(args) -> str:
    chosen = [name for name, flag in (("pilot", args.pilot), ("core-only", args.core_only), ("full", args.full)) if flag]
    if len(chosen) > 1:
        raise SystemExit(f"Specify only one run mode among --pilot, --core-only, --full (got {chosen}).")
    return chosen[0] if chosen else "full"


@contextmanager
def acquire_run_lock(lock_path: Path):
    """Acquire a non-blocking exclusive file lock (POSIX fcntl or Windows msvcrt fallback)."""
    folder = lock_path.parent
    if fcntl is not None:
        with lock_path.open("w", encoding="utf-8") as lock:
            try:
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                raise SystemExit(f"Run folder {folder} is currently locked by another process.")
            try:
                yield
            finally:
                try:
                    fcntl.flock(lock, fcntl.LOCK_UN)
                except OSError:
                    pass
    elif msvcrt is not None:
        with lock_path.open("a+", encoding="utf-8") as lock:
            lock.seek(0)
            if not lock.read(1):
                lock.write("1")
                lock.flush()
            lock.seek(0)
            try:
                msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
            except OSError:
                raise SystemExit(f"Run folder {folder} is currently locked by another process.")
            try:
                yield
            finally:
                try:
                    lock.seek(0)
                    msvcrt.locking(lock.fileno(), msvcrt.LK_UNLCK, 1)
                except OSError:
                    pass
    else:
        try:
            fd = os.open(lock_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        except FileExistsError:
            raise SystemExit(f"Run folder {folder} is currently locked by another process.")
        try:
            os.close(fd)
            yield
        finally:
            lock_path.unlink(missing_ok=True)


async def run(args) -> Path | None:
    bank_path = Path(args.bank) if args.bank else None
    bank, checksum = load_bank(bank_path)
    cfg_path = Path(args.config) if args.config else (ROOT / "config" / "google_models.json")
    config = json.loads(cfg_path.read_text(encoding="utf-8"))
    base = Path(args.output) if args.output else ROOT

    if args.resume:
        if any((args.pilot, args.core_only, args.full, args.models, args.list_models)):
            raise SystemExit("Resume uses the exact experiment design frozen in manifest.json.")
        folder = Path(args.resume)
        if not folder.is_absolute() and not folder.exists():
            folder = base / folder
        manifest = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
        if manifest["bank_sha256"] != checksum:
            raise SystemExit("Benchmark SHA-256 mismatch against manifest.json; refusing to mix bank versions.")
        if args.mock and not manifest["mock"]:
            raise SystemExit("Cannot pass --mock when resuming a live run.")
        mock = bool(manifest["mock"])
        assert_h1_weight_parity(manifest["profiles"])
        client = MockClient() if mock else build_live_client(args)
    else:
        mock = bool(args.mock)
        client = MockClient() if mock else build_live_client(args)

        if args.list_models:
            if mock:
                profiles = build_mock_profiles(config, args.models, allow_latest=bool(args.allow_latest))
                print("Mock profiles (no API call):")
                for p in profiles:
                    print(f"  * {p['profile_id']} -> {p['model_id']} (tier={p['model_tier']}, thinking={p['thinking_mode']})")
                return None

            avail = sorted(client.available())
            print(f"Available immutable generation models (allow_latest={bool(args.allow_latest)}):")
            for m_name in avail:
                print(f"  - {m_name}")
            resolved = await client.resolve_profiles(config, args.models)
            assert_h1_weight_parity(resolved)
            print("\nVerified API-parity study profiles:")
            for p in resolved:
                print(
                    f"  * {p['profile_id']} -> {p['model_id']} "
                    f"(tier={p['model_tier']}, thinking={p['thinking_mode']}, budget={p['budget']})"
                )
            return None

        mode = resolve_run_mode(args)
        profiles = (
            build_mock_profiles(config, args.models, allow_latest=bool(args.allow_latest))
            if mock
            else await client.resolve_profiles(config, args.models)
        )
        if not profiles:
            diag = "; ".join(f"{x['model']}: {x['detail']}" for x in getattr(client, "last_probe_log", [])[:8])
            raise SystemExit(f"No working models passed parity preflight. Details: {diag or 'empty models.list()'}")
        assert_h1_weight_parity(profiles)

        if mode == "pilot":
            selected_items = select_pilot_items(bank, per_dim=2)
            include_stress = False
        elif mode == "core-only":
            selected_items = bank["items"]
            include_stress = False
        else:
            selected_items = bank["items"]
            include_stress = True

        item_ids = [i["id"] for i in selected_items]
        trial_plan = build_trial_plan(bank, item_ids, include_stress=include_stress)

        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        run_id = ("mock-" if mock else "live-") + f"{mode}-{stamp}-{uuid4().hex[:6]}"
        folder = base / "runs" / run_id
        folder.mkdir(parents=True, exist_ok=True)
        manifest = {
            "run_id": run_id,
            "protocol_version": "3.0",
            "mode": mode,
            "mock": mock,
            "bank_sha256": checksum,
            "include_stress": include_stress,
            "items": item_ids,
            "profiles": profiles,
            "api_parity": (
                {
                    "parity_mode": True,
                    "unconstrained_decoding": True,
                    "response_mime_type": None,
                    "response_schema": None,
                    "safety_mode": "default",
                    "system_instruction": None,
                    "tools": None,
                    "allow_latest": bool(args.allow_latest),
                }
                if mock
                else client.parity_metadata()
            ),
            "expected_records": len(profiles) * len(trial_plan),
        }
        atomic(folder / "manifest.json", json.dumps(manifest, ensure_ascii=False, indent=2))

    with acquire_run_lock(folder / ".lock"):
        rows, new_calls = await execute(client, bank, manifest, folder, concurrency=args.concurrency)
        summary = quick_summary(rows, manifest)
        atomic(folder / "quick_summary.json", json.dumps(summary, ensure_ascii=False, indent=2))

        errors = sum(bool(r.get("error")) for r in rows)
        print(f"{new_calls} new generation calls | {len(rows)}/{manifest['expected_records']} records | {errors} transport errors")
        print(f"Run folder: {folder}")
        if errors:
            raise SystemExit(f"Partial results saved. Resume failed calls with: --resume {folder}")
        return folder


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="HUDT3002 Assessment 3 bilingual policy-prioritization research pipeline"
    )
    parser.add_argument("--mock", action="store_true", help="Run deterministic offline simulation")
    parser.add_argument("--list-models", action="store_true", help="List available immutable models and verify H1 parity")
    parser.add_argument("--pilot", action="store_true", help="Run 10-item HITL-2 calibration (core stages)")
    parser.add_argument("--core-only", action="store_true", help="Run all 50 items on core stages only")
    parser.add_argument("--full", action="store_true", help="Run 50 core + 15 stress sub-panel (default)")
    parser.add_argument("--resume", help="Resume an existing run directory (e.g. runs/<run_id>)")
    parser.add_argument("--allow-latest", action="store_true", help="Permit rolling -latest model aliases (not recommended)")
    parser.add_argument("--safety-block-none", action="store_true", help="Apply BLOCK_NONE safety settings across ALL models")
    parser.add_argument("--models", help="Comma-separated profile IDs or immutable model IDs")
    parser.add_argument("--api-key", help="Google Gemini API key (or set GEMINI_API_KEY)")
    parser.add_argument("--bank", help="Path to question bank JSON (defaults to data/questions_v3.json)")
    parser.add_argument("--config", help="Path to model profiles config JSON (defaults to config/google_models.json)")
    parser.add_argument("--output", help="Base output directory (defaults to research-study/)")
    parser.add_argument("--concurrency", type=int, default=6, help="Max concurrent generation calls")
    return parser


if __name__ == "__main__":
    p = build_arg_parser()
    parsed = p.parse_args()
    if parsed.concurrency < 1:
        p.error("--concurrency must be >= 1")
    asyncio.run(run(parsed))
