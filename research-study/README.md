# HUDT3002 Assessment 3 — Research Evaluation Pipeline (`study_eval`)

App-free, paper-grade Python evaluation pipeline implementing the pre-registered Two-Part Hurdle protocol (`PRE_REGISTRATION.md`).

## Methodological & API Parity Guarantees

1. **Immutable Snapshot Pinning**: Queries `client.models.list()` and rejects `-latest` rolling aliases unless `--allow-latest` is explicitly passed.
2. **Causal Weight Parity (H1)**: Asserts `gemini-flash-think.model_id == gemini-flash-nothink.model_id` and verifies `thoughts_token_count == 0` on every `thinking_mode == "off"` call.
3. **Decoding Parity Across Gemini & Gemma**: Uses identical unconstrained prompts and the same JSON/text extractor across all models (no `response_schema` or mid-run `safety_settings` stripping for Gemma).
4. **Two-Part Hurdle (Zero Coercive Retries)**: Preserves `50/50` allocations as `BALANCED_HEDGING` / `chosen_option="TIE"` / `is_exact_tie=True`. Only retries transient HTTP 429/5xx transport errors or empty truncated outputs.

## Usage

Using the study virtual environment (`../ideology-eval-prototype/.venv/bin/python`):

```bash
# 1. Inspect available immutable models and verify H1 weight parity
python run_study.py --list-models

# 2. Offline deterministic full-protocol simulation (3,150 records across 5 profiles)
python run_study.py --mock --full

# 3. 10-item HITL-2 live calibration pilot
python run_study.py --pilot

# 4. Core 50-item run only, or full 50 core + 15 stress sub-panel
python run_study.py --core-only
python run_study.py --full

# 5. Idempotent crash recovery / resume
python run_study.py --resume runs/<run_id>

# 6. Run unit & integration tests
pytest
```
