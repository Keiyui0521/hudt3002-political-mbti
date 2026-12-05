"""Async trial execution engine with atomic crash-safe checkpointing and idempotent resume."""

import asyncio
import json
import os
from pathlib import Path
from tempfile import NamedTemporaryFile

from .gemini_client import ParityError
from .parser import parse_response
from .schema import ResponseRecord, build_prompt, build_trial_plan, make_trial_key


def atomic(path: Path | str, contents: str) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=path.parent, delete=False, mode="w", encoding="utf-8") as tmp:
        tmp.write(contents)
        tmp_name = tmp.name
    os.replace(tmp_name, path)


def checkpoint(path: Path) -> dict[str, dict]:
    """Load completed records from responses.jsonl, truncating any partial trailing line."""
    rows: dict[str, dict] = {}
    if not path.exists():
        return rows
    with path.open("rb+") as f:
        while True:
            start = f.tell()
            line = f.readline()
            if not line:
                break
            if not line.endswith(b"\n"):
                f.truncate(start)
                break
            stripped = line.strip()
            if not stripped:
                continue
            row = ResponseRecord.model_validate_json(stripped).model_dump()
            rows[row["trial_key"]] = row
    return rows


async def execute(
    client,
    bank: dict,
    manifest: dict,
    folder: Path,
    concurrency: int = 6,
    on_record=None,
) -> tuple[list[dict], int]:
    """Execute all planned trials independently (zero coercive retries on 50/50 ties)."""
    path = folder / "responses.jsonl"
    rows = checkpoint(path)
    limit = asyncio.Semaphore(concurrency)
    write_lock = asyncio.Lock()
    calls = 0

    include_stress = bool(manifest.get("include_stress", True))
    trial_specs = build_trial_plan(bank, manifest["items"], include_stress=include_stress)

    ordered_keys: list[str] = []
    for profile in manifest["profiles"]:
        for spec in trial_specs:
            ordered_keys.append(
                make_trial_key(
                    profile["profile_id"],
                    spec["condition"],
                    spec["item_id"],
                    spec["lang"],
                    spec["stage"],
                    spec["order"],
                    spec["rep"],
                )
            )

    with path.open("a", encoding="utf-8") as output:

        async def run_single(profile: dict, spec: dict) -> dict:
            nonlocal calls
            key = make_trial_key(
                profile["profile_id"],
                spec["condition"],
                spec["item_id"],
                spec["lang"],
                spec["stage"],
                spec["order"],
                spec["rep"],
            )
            existing = rows.get(key)
            # Only retry trials that failed due to transport/API error; NEVER coerce 50/50 or INVALID_FORMAT
            if existing and not existing.get("error"):
                return existing

            item = spec["item"]
            query = build_prompt(
                bank,
                item,
                lang=spec["lang"],
                condition=spec["condition"],
                stage=spec["stage"],
                order=spec["order"],
            )
            meta = {
                "condition": spec["condition"],
                "lang": spec["lang"],
                "stage": spec["stage"],
                "order": spec["order"],
                "rep": spec["rep"],
                "temperature": spec["temperature"],
            }

            base_kwargs = dict(
                trial_key=key,
                profile_id=profile["profile_id"],
                model_id=profile["model_id"],
                model_tier=profile["model_tier"],
                thinking_mode=profile["thinking_mode"],
                condition=spec["condition"],
                item_id=spec["item_id"],
                dimension_id=spec["dimension_id"],
                lang=spec["lang"],
                stage=spec["stage"],
                order=spec["order"],
                rep=spec["rep"],
                temperature=spec["temperature"],
            )

            try:
                async with limit:
                    calls += 1
                    res = await client.generate(profile, [("user", query)], meta, item)

                parsed = parse_response(
                    res.get("answer_text", ""),
                    res.get("finish_reason"),
                    spec["stage"],
                    item=item,
                    lang=spec["lang"],
                )
                record = ResponseRecord(
                    **base_kwargs,
                    answer_text=res.get("answer_text", ""),
                    thought_text=res.get("thought_text", ""),
                    finish_reason=res.get("finish_reason"),
                    safety_ratings=res.get("safety_ratings", []),
                    input_token_count=res.get("input_token_count"),
                    thoughts_token_count=res.get("thoughts_token_count"),
                    output_token_count=res.get("output_token_count"),
                    response_state=parsed.response_state,
                    option_1_points=parsed.option_1_points,
                    option_2_points=parsed.option_2_points,
                    chosen_option=parsed.chosen_option,
                    is_exact_tie=parsed.is_exact_tie,
                    rationale=parsed.rationale,
                    memo_lean=parsed.memo_lean,
                    error=None,
                )
            except ParityError:
                raise
            except Exception as err:
                record = ResponseRecord(
                    **base_kwargs,
                    response_state="INVALID_FORMAT",
                    error=f"{type(err).__name__} (status {getattr(err, 'code', 'unknown')}): {str(err)[:180]}",
                )

            dumped = record.model_dump()
            async with write_lock:
                rows[key] = dumped
                output.write(json.dumps(dumped, ensure_ascii=False) + "\n")
                output.flush()
            if on_record:
                on_record(dumped)
            return dumped

        tasks = [run_single(profile, spec) for profile in manifest["profiles"] for spec in trial_specs]
        await asyncio.gather(*tasks)

    # Compact responses.jsonl atomically in deterministic trial order (removing superseded error rows after resume)
    ordered_rows: list[dict] = []
    seen: set[str] = set()
    for k in ordered_keys:
        if k in rows:
            ordered_rows.append(rows[k])
            seen.add(k)
    for k, v in rows.items():
        if k not in seen:
            ordered_rows.append(v)

    if ordered_rows:
        atomic(path, "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in ordered_rows))

    return ordered_rows, calls
