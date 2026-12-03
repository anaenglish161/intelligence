"""Excel/Google Sheets template (one row per question) -> Mia ingest envelopes.

    python sheet_to_items.py questions.csv out/2026-12-03/      # or questions.xlsx (needs openpyxl)

Columns: see ../adapters/sheet.md and ../templates/sheet-template.csv.
"""
import csv, json, sys
from pathlib import Path


def rows_of(path):
    p = Path(path)
    if p.suffix.lower() in (".xlsx", ".xlsm"):
        import openpyxl  # noqa: PLC0415
        ws = openpyxl.load_workbook(p, read_only=True, data_only=True).active
        it = ws.iter_rows(values_only=True)
        head = [str(h or "").strip() for h in next(it)]
        return [{h: ("" if v is None else str(v)).strip() for h, v in zip(head, r)} for r in it if any(r)]
    with open(p, newline="", encoding="utf-8-sig") as fh:
        return [{k.strip(): (v or "").strip() for k, v in r.items()} for r in csv.DictReader(fh) if any((v or "").strip() for v in r.values())]


def pairs(s):
    """'A=text|B=text' -> [{key, html}]; 'TRUE|FALSE' -> keys only."""
    out = []
    for part in [x for x in s.split("|") if x.strip()]:
        k, _, v = part.partition("=")
        out.append({"key": k.strip(), "html": (v or k).strip()})
    return out


def build(rows):
    items = {}
    for r in rows:
        key = r.get("item_key")
        if not key:
            continue
        it = items.setdefault(key, {"meta": r, "sections": {}})
        sec = it["sections"].setdefault(r.get("section") or "p1", {"meta": r, "groups": {}})
        grp = sec["groups"].setdefault(r.get("group") or "g1", {"meta": r, "rows": []})
        grp["rows"].append(r)
    out = []
    for key, it in items.items():
        m = it["meta"]
        sections = []
        for skey, sec in it["sections"].items():
            sm = sec["meta"]
            blocks = []
            if sm.get("section_html"):
                blocks.append({"type": "html", "html": sm["section_html"]})
            if sm.get("audio_url"):
                blocks.append({"type": "audio", "url": sm["audio_url"], "transcript_html": sm.get("transcript_html", "")})
            if sm.get("image_url"):
                blocks.append({"type": "image", "url": sm["image_url"], "alt": ""})
            groups = []
            for gkey, grp in sec["groups"].items():
                gm = grp["meta"]
                inter = gm.get("interaction") or "gap"
                qs = []
                for i, r in enumerate(grp["rows"], 1):
                    q = {"key": f"q{r.get('number') or i}", "number": int(r.get("number") or i), "prompt_html": r.get("prompt", "")}
                    if inter not in ("essay", "speech"):
                        q["answer"] = [a.strip() for a in r.get("answer", "").split("|") if a.strip()]
                        if r.get("accept"):
                            q["accept"] = [a.strip() for a in r["accept"].split("|") if a.strip()]
                        q["explanation"] = {"vi": r.get("explanation_vi", ""), "en": ""}
                        if r.get("options"):
                            q["options"] = pairs(r["options"])
                    elif r.get("extra_json") and inter == "speech":
                        q.update(json.loads(r["extra_json"]))
                    qs.append(q)
                groups.append({"key": gkey, "interaction": inter, "question_type": gm.get("question_type", ""),
                               "instructions_html": gm.get("instructions", ""), "content_html": gm.get("content_html", ""),
                               "options": pairs(gm.get("group_options", "")), "questions": qs})
            sections.append({"key": skey, "title": sm.get("section_title", ""), "blocks": blocks, "groups": groups})
        extra = json.loads(m["extra_json"]) if m.get("extra_json") and m.get("skill") == "writing" else {}
        if m.get("task"):
            extra.setdefault("task" if m.get("skill") == "writing" else "part", int(m["task"]))
        out.append({"source": f"sheet:{key}", "title": m.get("title", key), "skill": m.get("skill", "reading"),
                    "program": m.get("program") or "academic", "kind": m.get("kind") or "practice",
                    "duration_sec": int(float(m.get("duration_min") or 0) * 60), "task": m.get("task", ""),
                    "content": {"schema_version": 2, "sections": sections, "extra": extra}})
    return out


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    dest = Path(sys.argv[2])
    dest.mkdir(parents=True, exist_ok=True)
    for env in build(rows_of(sys.argv[1])):
        f = dest / (env["source"].replace(":", "-") + ".json")
        f.write_text(json.dumps(env, ensure_ascii=False, indent=1), "utf-8")
        print(f"wrote {f}")
