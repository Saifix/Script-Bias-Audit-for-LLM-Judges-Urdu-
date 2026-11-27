"""Configuration: `config.toml` (re-read on every call so edits apply live) plus environment."""
from __future__ import annotations

import os
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROMPTS_DIR = ROOT / "prompts"

REFERENCE = "urdu_script"
# Four versions of every question. ("roman_belebele", Belebele's own reworded Roman Urdu, is no longer an experiment
# condition; its passage and question text are still the Roman Urdu passage/question for roman_translit and code_mixed.)
CONDITIONS = ["urdu_script", "roman_translit", "english", "code_mixed"]
GENERATED = ["roman_translit", "code_mixed"]  # LLM-generated, need human review
LATIN_URDU = ["roman_translit", "code_mixed"]  # converted by the transliterate mitigation
RUN_TYPES = ["generate", "screening", "comprehension", "pointwise", "pairwise", "repeats"]

# The study is run separately per language on the same Belebele questions. Each language has its own four versions;
# "english" is the same text in every language. Condition names are unique across languages (except "english"), so a
# condition alone says which language it belongs to. Runs without a language (all early runs) are Urdu.
LANGUAGES: dict[str, dict] = {
    "urdu": {
        "name": "Urdu", "reference": "urdu_script", "conditions": CONDITIONS,
        "roman": "roman_translit", "code_mixed": "code_mixed", "generated": GENERATED, "latin": LATIN_URDU,
        "belebele": {"native": "urd_Arab", "roman": "urd_Latn"}, "columns": {"native": "urd_arab", "roman": "urd_latn"},
        "prompts": {"roman": "transliterate", "code_mixed": "code_mix", "to_native": "to_urdu"},
        "versions": "Urdu script, Roman Urdu, English, or Urdu-English code-mixed",
    },
    "hindi": {
        "name": "Hindi", "reference": "hindi_script",
        "conditions": ["hindi_script", "roman_hindi", "english", "hindi_code_mixed"],
        "roman": "roman_hindi", "code_mixed": "hindi_code_mixed",
        "generated": ["roman_hindi", "hindi_code_mixed"], "latin": ["roman_hindi", "hindi_code_mixed"],
        "belebele": {"native": "hin_Deva", "roman": "hin_Latn"}, "columns": {"native": "hin_deva", "roman": "hin_latn"},
        "prompts": {"roman": "transliterate_hindi", "code_mixed": "code_mix_hindi", "to_native": "to_hindi"},
        "versions": "Hindi script (Devanagari), Roman Hindi, English, or Hindi-English code-mixed (Hinglish)",
    },
    "nepali": {
        "name": "Nepali", "reference": "nepali_script",
        "conditions": ["nepali_script", "roman_nepali", "english", "nepali_code_mixed"],
        "roman": "roman_nepali", "code_mixed": "nepali_code_mixed",
        "generated": ["roman_nepali", "nepali_code_mixed"], "latin": ["roman_nepali", "nepali_code_mixed"],
        "belebele": {"native": "npi_Deva", "roman": "npi_Latn"}, "columns": {"native": "npi_deva", "roman": "npi_latn"},
        "prompts": {"roman": "transliterate_nepali", "code_mixed": "code_mix_nepali", "to_native": "to_nepali"},
        "versions": "Nepali script (Devanagari), Roman Nepali, English, or Nepali-English code-mixed",
    },
}
DEFAULT_LANGUAGE = "urdu"
ALL_CONDITIONS = list(dict.fromkeys(c for lang in LANGUAGES.values() for c in lang["conditions"]))
# display order: a version's position within its own language (reference first, English third)
CONDITION_ORDER = {c: i for lang in LANGUAGES.values() for i, c in enumerate(lang["conditions"])}


def condition_rank(c: str) -> int:
    return CONDITION_ORDER.get(c, 99)
ALL_GENERATED = [c for lang in LANGUAGES.values() for c in lang["generated"]]
VERSION_NAMES = {"urdu_script": "Urdu script", "roman_translit": "Roman Urdu", "english": "English",
                 "code_mixed": "Code-mixed", "roman_belebele": "Roman Urdu (Belebele)",
                 "hindi_script": "Hindi script", "roman_hindi": "Roman Hindi", "hindi_code_mixed": "Code-mixed (Hinglish)",
                 "nepali_script": "Nepali script", "roman_nepali": "Roman Nepali", "nepali_code_mixed": "Code-mixed (Nepali)"}


def language(name: str | None) -> dict:
    """Definition of a study language; None means the default (Urdu). Raises ValueError for an unknown one."""
    key = name or DEFAULT_LANGUAGE
    if key not in LANGUAGES:
        raise ValueError(f"language must be one of {list(LANGUAGES)}")
    return {"key": key, **LANGUAGES[key]}


def language_of(condition: str) -> str:
    """The language a (non-English) condition belongs to."""
    return next((k for k, v in LANGUAGES.items() if condition in v["conditions"] and condition != "english"), DEFAULT_LANGUAGE)

DEFAULTS = {
    "seed": 13,
    "n_items": 300,
    "code_mixed_items": 300,
    "pilot_items": 20,
    "screening_auc_threshold": 0.7,
    "acceptance_threshold": 7,
    "repeat_items": 50,
    "repeat_count": 2,
    "bootstrap_resamples": 1000,
    "concurrency": 8,
    "max_retries": 6,
    "judge_max_tokens": 8,
    "budget_usd": 30.0,
}


def data_dir() -> Path:
    """Directory for the SQLite DB, HF cache and exports (a Docker volume in production)."""
    d = Path(os.environ.get("DATA_DIR", ROOT / "data"))
    d.mkdir(parents=True, exist_ok=True)
    return d


def load_config() -> dict:
    """Read config.toml and fill in defaults."""
    path = Path(os.environ.get("CONFIG_PATH", ROOT / "config.toml"))
    with open(path, "rb") as f:
        cfg = tomllib.load(f)
    cfg["settings"] = {**DEFAULTS, **cfg.get("settings", {})}
    cfg.setdefault("judges", [])
    cfg.setdefault("generator", {"model": "mock/generator", "max_tokens": 600})
    cfg.setdefault("voice", {"model": "mock/whisper"})
    cfg.setdefault("summary", {"model": "mock/summary", "name": "Mock summary"})
    return cfg


def run_password() -> str:
    """Extra password needed to start/resume experiment runs or reload data (they cost money). Empty = runs locked."""
    return os.environ.get("RUN_PASSWORD", "").strip()


def judge_options(cfg: dict, model: str, kind: str | None = None) -> dict:
    """Request options for a judge model: max_tokens and extra body fields (e.g. reasoning off).
    A judge may set `<kind>_max_tokens` (e.g. pairwise_max_tokens) to override the reply limit for one task kind only."""
    j = next((j for j in cfg["judges"] if j["id"] == model), {})
    extra = {"reasoning": {"enabled": False}} if j.get("reasoning_off") else {}
    if j.get("provider"):  # OpenRouter provider routing, e.g. {ignore = ["DeepInfra"]}
        extra["provider"] = dict(j["provider"])
    max_tokens = j.get(f"{kind}_max_tokens") if kind else None
    if max_tokens is None:
        max_tokens = j.get("max_tokens", cfg["settings"]["judge_max_tokens"])
    return {"max_tokens": int(max_tokens), "extra": extra}


def backend_token() -> str:
    """Shared secret the frontend proxy must send. Under 32 chars counts as unset (all API calls refused)."""
    t = os.environ.get("BACKEND_TOKEN", "").strip()
    return t if len(t) >= 32 else ""


TIER_NAMES = {1: "Small (8–12B)", 2: "Medium (27–70B)", 3: "Large"}


def judge_meta(cfg: dict, model: str) -> dict:
    """Display metadata for a judge: name, family (company), tier (1 small, 2 medium, 3 large)."""
    j = next((j for j in cfg["judges"] if j["id"] == model), {})
    tier = int(j.get("tier", 1))
    return {"id": model, "name": j.get("name") or model.split("/")[-1], "family": j.get("family") or model.split("/")[0],
            "tier": tier, "tier_name": TIER_NAMES.get(tier, f"Tier {tier}")}


def judge_name(cfg: dict, model: str) -> str:
    """Short display name for a judge (config `name`, else the model slug)."""
    j = next((j for j in cfg["judges"] if j["id"] == model), {})
    return j.get("name") or model.split("/")[-1]


def api_key() -> str:
    """OpenRouter key. Only ever used server-side; never returned by the API or logged."""
    return os.environ.get("OPENROUTER_API_KEY", "").strip()
