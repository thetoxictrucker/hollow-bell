#!/usr/bin/env python3
"""
FamBam Studios — Hollow Bell Live-Ops Patch Bot
Connects to Gemini API to read PLAYTEST_NOTES.md (and optional Google Doc export URL)
and propose a schema-validated update to live_patch.json via Pull Request.
Director signs off by clicking Merge on GitHub -> Cloudflare Pages deploys in ~30s.
"""
import json
import os
import sys
import urllib.request
from pathlib import Path

GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "").strip()
GEMINI_MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.8-flash")
CANON_DOC_TXT_URL = os.environ.get("CANON_DOC_TXT_URL", "").strip()

ROOT = Path(__file__).resolve().parent.parent
PATCH_PATH = ROOT / "live_patch.json"
NOTES_PATH = ROOT / "PLAYTEST_NOTES.md"


def fetch_optional_canon() -> str:
    if not CANON_DOC_TXT_URL:
        return ""
    try:
        with urllib.request.urlopen(CANON_DOC_TXT_URL, timeout=15) as r:
            return r.read().decode("utf-8", errors="ignore")[:8000]
    except Exception as e:
        print(f"[Warn] Could not fetch optional canon URL: {e}", file=sys.stderr)
        return ""


def call_gemini(prompt: str) -> str:
    if not GEMINI_API_KEY:
        raise RuntimeError("Missing GEMINI_API_KEY environment variable.")
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{GEMINI_MODEL}:generateContent"
    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {
            "responseMimeType": "application/json",
            "temperature": 0.25
        }
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
                headers={"Content-Type": "application/json", "x-goog-api-key": GEMINI_API_KEY},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=180) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return data["candidates"][0]["content"]["parts"][0]["text"]


def validate_patch(old_p: dict, new_p: dict) -> None:
    required_keys = ["patch_version", "economy", "combat", "disciplines", "boss_relics"]
    for k in required_keys:
        if k not in new_p:
            raise ValueError(f"Missing required key: {k}")
    # Guardrails so the bot can never break the hardcore curve
    w1_cap = new_p["economy"]["wave1_coin_cap"]
    if not (10 <= w1_cap <= 45):
        raise ValueError(f"wave1_coin_cap out of safe hardcore bounds (10-45): {w1_cap}")
    if new_p["combat"]["total_waves"] != 20:
        raise ValueError("total_waves must stay locked at 20.")
    raw_str = json.dumps(new_p).lower()
    if "good ki" in raw_str or "good_ki" in raw_str:
        raise ValueError("Canon violation: deprecated term 'Good Ki' detected.")


def main():
    current_patch = json.loads(PATCH_PATH.read_text(encoding="utf-8"))
    notes = NOTES_PATH.read_text(encoding="utf-8") if NOTES_PATH.exists() else ""
    canon = fetch_optional_canon()

    prompt = f"""You are the FamBam Studios Engineering & Balance Panel for Hollow Bell.
Update live_patch.json based strictly on the Director's PLAYTEST_NOTES.md below.
Keep all canon rules intact (ZERO 'Good Ki', 20 waves, Hardcore Brotato x VS x Diablo pacing).
Bump patch_version (e.g. 1.0.1-hardcore) and return ONLY the complete valid JSON object.

CURRENT live_patch.json:
{json.dumps(current_patch, indent=2)}

DIRECTOR PLAYTEST_NOTES.md:
{notes}

OPTIONAL CANON EXCERPT:
{canon}
"""
    raw = call_gemini(prompt)
    updated = json.loads(raw)
    validate_patch(current_patch, updated)
    PATCH_PATH.write_text(json.dumps(updated, indent=2) + "\n", encoding="utf-8")
    print(f"Successfully updated live_patch.json -> {updated['patch_version']}")


if __name__ == "__main__":
    main()
