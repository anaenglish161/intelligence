"""Checks a Mia ingest envelope before upload. Mirrors Mia\\Core\\Schema::validate() + Ingest::item() rules.

    python validate.py file.json [more.json …]     # exit 1 when any file is invalid
"""
import json, re, sys
from pathlib import Path

INTERACTIONS = {"choice", "multi_choice", "select", "gap", "essay", "speech", "dictation", "shadow"}
AUTO = {"choice", "multi_choice", "select", "gap"}
SKILLS = {"reading", "listening", "writing", "speaking", "dictation", "shadowing", "vocabulary", "grammar"}
BLOCKS = {"html", "passage", "audio", "image", "video"}


def validate_content(d):
    err = []
    if not isinstance(d, dict):
        return ["content must be an object"]
    if d.get("schema_version") != 2:
        err.append("schema_version must be 2")
    secs = d.get("sections")
    if not isinstance(secs, list) or not secs:
        return err + ["sections must be a non-empty array"]
    keys, numbers = set(), []
    for si, s in enumerate(secs):
        if not s.get("key"):
            err.append(f"sections[{si}].key is required")
        for bi, b in enumerate(s.get("blocks") or []):
            if b.get("type") not in BLOCKS:
                err.append(f"sections[{si}].blocks[{bi}].type must be html|passage|audio|image|video")
            if b.get("type") in ("audio", "image", "video") and not (b.get("url") or b.get("media")):
                err.append(f"sections[{si}].blocks[{bi}] needs url or media")
        for gi, g in enumerate(s.get("groups") or []):
            where = f"sections[{si}].groups[{gi}]"
            it = g.get("interaction")
            if it not in INTERACTIONS:
                err.append(f"{where}.interaction must be one of {sorted(INTERACTIONS)}")
            if not g.get("questions"):
                err.append(f"{where}.questions is empty")
            for qi, q in enumerate(g.get("questions") or []):
                k = str(q.get("key") or "")
                if not k:
                    err.append(f"{where}.questions[{qi}].key is required")
                elif k in keys:
                    err.append(f"{where}.questions[{qi}].key '{k}' is duplicated")
                keys.add(k)
                if it in AUTO:
                    span = max(1, len(q.get("answer") or [])) if it == "multi_choice" else 1  # "choose THREE" = 3 numbers
                    numbers.extend(range(int(q.get("number") or 0), int(q.get("number") or 0) + span))
                    if not q.get("answer"):
                        err.append(f"{where}.questions[{qi}] ({k}) has no answer")
                if it in ("dictation", "shadow") and not str(q.get("text") or "").strip():
                    err.append(f"{where}.questions[{qi}] ({k}) needs text")
                if it in ("choice", "multi_choice") and not (q.get("options") or g.get("options")):
                    err.append(f"{where}.questions[{qi}] ({k}) needs options")
            content = g.get("content_html") or ""
            for ph in re.findall(r'data-q="([^"]+)"', content):
                if ph not in {str(q.get("key")) for q in g.get("questions") or []}:
                    err.append(f"{where}.content_html placeholder data-q=\"{ph}\" has no question")
    if numbers and sorted(numbers) != list(range(min(numbers), min(numbers) + len(numbers))):
        err.append(f"question numbers are not continuous: {sorted(numbers)[:12]}…")
    return err


def validate_envelope(e):
    err = []
    if not re.match(r"^[a-z0-9_-]+:[A-Za-z0-9._/-]+$", str(e.get("source", ""))):
        err.append('source must look like "origin:id"')
    if not str(e.get("title", "")).strip():
        err.append("title is required")
    if e.get("skill") not in SKILLS:
        err.append("skill must be reading|listening|writing|speaking|dictation|shadowing|vocabulary|grammar")
    return err + validate_content(e.get("content"))


if __name__ == "__main__":
    bad = 0
    for p in sys.argv[1:]:
        errors = validate_envelope(json.loads(Path(p).read_text("utf-8")))
        bad += bool(errors)
        print(("INVALID " if errors else "ok      ") + p + ("".join("\n  - " + x for x in errors)))
    sys.exit(1 if bad else 0)
