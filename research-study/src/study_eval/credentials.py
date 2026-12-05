"""API key loading and sanitization for Google AI Studio / Gemini API."""

import json
import os
import re
from pathlib import Path

CONFIG_DIR = Path.home() / ".config" / "ideology-eval"
CREDENTIALS_FILE = CONFIG_DIR / "credentials.json"


def clean_api_key(raw: str | None) -> str:
    """Strip assignment prefixes, quotes, and whitespace from an API key."""
    if not raw:
        return ""
    s = str(raw).strip()
    m = re.match(r"^(?:export\s+)?(?:GEMINI_API_KEY|GOOGLE_API_KEY)\s*=\s*(.+)$", s, re.I)
    if m:
        s = m.group(1).strip()
    s = s.strip("\"'`").strip()
    s = re.sub(r"\s+", "", s)
    return s


def mask_api_key(key: str) -> str:
    """Mask an API key for safe logging."""
    if not key:
        return ""
    if len(key) <= 10:
        return key[:2] + "*" * max(2, len(key) - 4) + key[-2:]
    return f"{key[:6]}******{key[-4:]}"


def detect_key_issue(key: str) -> str | None:
    """Return a diagnostic message if an API key is visibly invalid, else None."""
    if not key:
        return "API key is empty."
    if key.startswith("sk-or-"):
        return "Detected OpenRouter key (sk-or-...); Google AI Studio / Gemini API key required."
    if key.startswith("sk-"):
        return "Detected OpenAI-format key (sk-...); Google AI Studio / Gemini API key required."
    if len(key) < 20:
        return "API key appears too short; please verify the full Gemini API key."
    return None


def load_saved_key(project_root: Path | None = None) -> tuple[str, str]:
    """Return (clean_key, source_label) from environment, .env, or saved credentials."""
    for env_var in ("GEMINI_API_KEY", "GOOGLE_API_KEY"):
        cleaned = clean_api_key(os.getenv(env_var))
        if cleaned:
            return cleaned, f"env:{env_var}"

    if project_root:
        for candidate_root in (project_root, project_root.parent / "ideology-eval-prototype"):
            env_path = candidate_root / ".env"
            if env_path.is_file():
                for line in env_path.read_text(encoding="utf-8").splitlines():
                    k_name, sep, val = line.partition("=")
                    if sep and k_name.strip() in ("GEMINI_API_KEY", "GOOGLE_API_KEY"):
                        cleaned = clean_api_key(val)
                        if cleaned and cleaned != "your_key_here":
                            return cleaned, f"dotenv:{env_path}"

    if CREDENTIALS_FILE.is_file():
        try:
            data = json.loads(CREDENTIALS_FILE.read_text(encoding="utf-8"))
            k = clean_api_key(data.get("gemini_api_key"))
            if k:
                return k, "saved_credentials"
        except Exception:
            pass

    return "", "none"
