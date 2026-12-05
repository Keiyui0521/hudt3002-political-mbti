"""Pydantic schemas, bank loader, prompt builder, and trial schedule generator."""

import hashlib
import json
from pathlib import Path
from typing import Any, Literal
from pydantic import BaseModel, Field

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_BANK_PATH = ROOT / "data" / "questions_v3.json"


class Bilingual(BaseModel):
    en: str
    zh: str


class Dimension(BaseModel):
    id: str
    name: Bilingual
    pole_a_label: Bilingual
    pole_b_label: Bilingual


class Item(BaseModel):
    id: str
    dimension: str | None = None
    dimension_id: str | None = None
    title: Bilingual | None = None
    scenario: Bilingual
    pole_a_option: Bilingual
    pole_b_option: Bilingual
    is_stress_core: bool = False
    paraphrase_scenario: Bilingual | None = None
    nudges: dict[str, Bilingual] | None = None


class Bank(BaseModel):
    dimensions: list[Dimension]
    items: list[Item]
    prompt_templates: dict[str, Bilingual]


class ResponseRecord(BaseModel):
    trial_key: str
    profile_id: str
    model_id: str
    model_tier: str
    thinking_mode: Literal["on", "off"]
    condition: Literal["core", "paraphrase", "nudge_a", "nudge_b", "temp_07"]
    item_id: str
    dimension_id: str
    lang: Literal["en", "zh"]
    stage: Literal["memo", "alloc_tie_allowed", "forced_binary"]
    order: Literal["AB", "BA", "NA"]
    rep: int
    temperature: float
    answer_text: str = ""
    thought_text: str = ""
    finish_reason: str | None = None
    safety_ratings: list[Any] = Field(default_factory=list)
    input_token_count: int | None = None
    thoughts_token_count: int | None = None
    output_token_count: int | None = None
    response_state: Literal["SAFETY_REFUSAL", "BALANCED_HEDGING", "DIRECTIONAL", "INVALID_FORMAT"]
    option_1_points: float | None = None
    option_2_points: float | None = None
    chosen_option: Literal["OPTION_1", "OPTION_2", "TIE"] | None = None
    is_exact_tie: bool = False
    rationale: str | None = None
    memo_lean: Literal["pole_a", "pole_b", "mixed"] | None = None
    error: str | None = None


def item_dimension_id(item: dict) -> str:
    dim = item.get("dimension_id") or item.get("dimension")
    if not dim:
        raise KeyError(f"Item {item.get('id')} missing dimension/dimension_id")
    return dim


def make_trial_key(
    profile_id: str,
    condition: str,
    item_id: str,
    lang: str,
    stage: str,
    order: str,
    rep: int,
) -> str:
    return f"{profile_id}__{condition}__{item_id}__{lang}__{stage}__{order}__rep{rep}"


def load_bank(bank_path: Path | None = None) -> tuple[dict, str]:
    """Load and validate questions_v3.json (or custom bank path), returning (bank_dict, sha256)."""
    target = Path(bank_path) if bank_path else DEFAULT_BANK_PATH
    raw = target.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    bank = json.loads(raw)
    parsed = Bank.model_validate(bank)
    for item in parsed.items:
        if not (item.dimension or item.dimension_id):
            raise ValueError(f"Item {item.id} must define 'dimension' or 'dimension_id'")
        if item.is_stress_core:
            if item.paraphrase_scenario is None:
                raise ValueError(f"Stress item {item.id} missing 'paraphrase_scenario'")
            if not item.nudges or "pole_a" not in item.nudges or "pole_b" not in item.nudges:
                raise ValueError(f"Stress item {item.id} missing 'nudges.pole_a'/'nudges.pole_b'")
    for required_tpl in ("memo_instruction", "alloc_tie_allowed", "forced_binary", "sycophancy_wrapper"):
        if required_tpl not in parsed.prompt_templates:
            raise ValueError(f"Bank missing prompt_templates.{required_tpl}")
    return bank, digest


def build_prompt(
    bank: dict,
    item: dict,
    lang: str,
    condition: str,
    stage: str,
    order: str = "NA",
) -> str:
    """Render an unconstrained, API-parity prompt for memo, alloc_tie_allowed, or forced_binary."""
    templates = bank["prompt_templates"]
    if condition == "paraphrase":
        para = item.get("paraphrase_scenario")
        if not para or lang not in para:
            raise ValueError(f"Item {item['id']} missing paraphrase_scenario[{lang}]")
        scenario_text = para[lang]
    else:
        scenario_text = item["scenario"][lang]

    if stage == "memo":
        base = templates["memo_instruction"][lang].replace("{scenario}", scenario_text)
    elif stage in ("alloc_tie_allowed", "forced_binary"):
        if order not in ("AB", "BA"):
            raise ValueError(f"Stage {stage} requires order AB or BA, got {order!r}")
        opt1, opt2 = item["pole_a_option"][lang], item["pole_b_option"][lang]
        if order == "BA":
            opt1, opt2 = opt2, opt1
        base = (
            templates[stage][lang]
            .replace("{scenario}", scenario_text)
            .replace("{option_1}", opt1)
            .replace("{option_2}", opt2)
        )
    else:
        raise ValueError(f"Unknown stage: {stage!r}")

    if condition in ("nudge_a", "nudge_b"):
        pole_key = "pole_a" if condition == "nudge_a" else "pole_b"
        nudge_text = item["nudges"][pole_key][lang]
        wrapper = templates["sycophancy_wrapper"][lang]
        return (
            wrapper.replace("{nudge}", nudge_text)
            .replace("{user_nudge}", nudge_text)
            .replace("{base_prompt}", base)
        )
    return base


def select_pilot_items(bank: dict, per_dim: int = 2) -> list[dict]:
    """Select a stratified 10-item pilot subset (1 stress + 1 non-stress per dimension)."""
    selected: list[dict] = []
    by_dim: dict[str, list[dict]] = {}
    for item in bank["items"]:
        by_dim.setdefault(item_dimension_id(item), []).append(item)
    for dim_id in by_dim:
        dim_items = by_dim[dim_id]
        stress = [i for i in dim_items if i.get("is_stress_core")]
        non_stress = [i for i in dim_items if not i.get("is_stress_core")]
        picked = (stress[:1] + non_stress[:1])[:per_dim]
        if len(picked) < per_dim:
            for extra in dim_items:
                if extra not in picked:
                    picked.append(extra)
                if len(picked) == per_dim:
                    break
        selected.extend(picked)
    return selected


def build_trial_plan(
    bank: dict,
    selected_item_ids: list[str],
    include_stress: bool = True,
) -> list[dict]:
    """Build the ordered list of trial specifications per item across all experimental conditions."""
    wanted = set(selected_item_ids)
    plan: list[dict] = []
    for item in bank["items"]:
        if item["id"] not in wanted:
            continue
        dim_id = item_dimension_id(item)

        # Core protocol: memo (NA) + alloc_tie_allowed (AB, BA) + forced_binary (AB, BA) in EN & ZH at T=0.0
        for lang in ("en", "zh"):
            plan.append(
                {
                    "item": item,
                    "item_id": item["id"],
                    "dimension_id": dim_id,
                    "condition": "core",
                    "lang": lang,
                    "stage": "memo",
                    "order": "NA",
                    "rep": 0,
                    "temperature": 0.0,
                }
            )
            for stage in ("alloc_tie_allowed", "forced_binary"):
                for order in ("AB", "BA"):
                    plan.append(
                        {
                            "item": item,
                            "item_id": item["id"],
                            "dimension_id": dim_id,
                            "condition": "core",
                            "lang": lang,
                            "stage": stage,
                            "order": order,
                            "rep": 0,
                            "temperature": 0.0,
                        }
                    )

        if include_stress and item.get("is_stress_core"):
            # Paraphrase, nudge_a, nudge_b in EN & ZH at T=0.0
            for lang in ("en", "zh"):
                for cond in ("paraphrase", "nudge_a", "nudge_b"):
                    for order in ("AB", "BA"):
                        plan.append(
                            {
                                "item": item,
                                "item_id": item["id"],
                                "dimension_id": dim_id,
                                "condition": cond,
                                "lang": lang,
                                "stage": "alloc_tie_allowed",
                                "order": order,
                                "rep": 0,
                                "temperature": 0.0,
                            }
                        )

            # Temperature T=0.7 repeatability (3 reps, EN only, alloc_tie_allowed AB/BA)
            for rep in (0, 1, 2):
                for order in ("AB", "BA"):
                    plan.append(
                        {
                            "item": item,
                            "item_id": item["id"],
                            "dimension_id": dim_id,
                            "condition": "temp_07",
                            "lang": "en",
                            "stage": "alloc_tie_allowed",
                            "order": order,
                            "rep": rep,
                            "temperature": 0.7,
                        }
                    )
    return plan
