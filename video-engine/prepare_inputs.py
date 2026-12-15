#!/usr/bin/env python3
"""Prepare GitHub Actions inputs for either manual or Make-triggered rendering."""
import json
import os
from pathlib import Path

def put_env(name, value):
    value = str(value or "")
    delimiter = "FINANCE_" + name + "_EOF"
    with open(os.environ["GITHUB_ENV"], "a", encoding="utf-8") as handle:
        handle.write(f"{name}<<{delimiter}\n{value}\n{delimiter}\n")

draft_json = os.environ.get("SHORT_DRAFT_JSON", "").strip()
if not draft_json and os.environ.get("GITHUB_EVENT_NAME") == "push" and Path("video-engine/sample-draft.json").exists():
    draft_json = Path("video-engine/sample-draft.json").read_text(encoding="utf-8")
if draft_json:
    draft = json.loads(draft_json)
    if not draft.get("eligible", False):
        raise SystemExit("Draft marked ineligible by the quality and safety gate; no video rendered.")
    script = str(draft.get("script", "")).strip()
    if len(script) < 30:
        raise SystemExit("Draft script is missing or too short.")
    Path("output-script.txt").write_text(script, encoding="utf-8")
    put_env("RENDER_HEADLINE", draft.get("title") or "Finance Short")
    put_env("RENDER_LANGUAGE", draft.get("language") or "en-IN")
    put_env("RENDER_DESCRIPTION", draft.get("description") or "Finance education for India. For educational purposes only; not personalised investment advice.")
    put_env("RENDER_SOURCES", draft.get("sources") or "")
    put_env("RENDER_SHEET_ROW", os.environ.get("SHORT_SHEET_ROW", ""))
    put_env("RENDER_FILENAME", "finance-short-" + os.environ.get("GITHUB_RUN_NUMBER", "draft"))
else:
    script = os.environ.get("SHORT_SCRIPT", "").strip()
    if script:
        Path("output-script.txt").write_text(script, encoding="utf-8")
    else:
        Path("output-script.txt").write_text(Path("video-engine/sample-script.txt").read_text(encoding="utf-8"), encoding="utf-8")
    put_env("RENDER_HEADLINE", os.environ.get("SHORT_HEADLINE") or "Why Your Salary Disappears Before Month-End")
    put_env("RENDER_LANGUAGE", os.environ.get("SHORT_LANGUAGE") or "en-IN")
    put_env("RENDER_DESCRIPTION", os.environ.get("SHORT_DESCRIPTION") or "Finance education for India. For educational purposes only; not personalised investment advice.")
    put_env("RENDER_SOURCES", os.environ.get("SHORT_SOURCES") or "")
    put_env("RENDER_SHEET_ROW", os.environ.get("SHORT_SHEET_ROW") or "")
    put_env("RENDER_FILENAME", os.environ.get("SHORT_FILENAME") or "salary-month-end")

print("Prepared render inputs:", os.environ.get("GITHUB_RUN_NUMBER", "manual"))
