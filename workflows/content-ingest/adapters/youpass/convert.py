"""YouPass quiz JSON (public API, licensed) -> Mia ingest envelope (schema v2). Used by sync.py.

Media stay as remote URLs (cms.youpass.vn); they are not copied to the site.
"""
import json, re

CMS = "https://cms.youpass.vn/assets/"
QTYPE = {"GAP_FILLING": "gap_fill", "NOTE_COMPLETION": "note_completion", "SINGLE_CHOICE": "mcq",
         "MULTIPLE_CHOICE_MANY": "mcq_many", "SINGLE_SELECTION": "tfng", "TABLE_SELECTION": "table_selection",
         "MATCHING_FEATURES": "matching_features", "MATCHING_ENDINGS": "matching_endings",
         "MATCHING_HEADINGS": "matching_heading"}
TFNG = [{"key": v, "html": v} for v in ("TRUE", "FALSE", "NOT GIVEN")]


def arr(v):
    if isinstance(v, str):
        try:
            v = json.loads(v)
        except ValueError:
            return []
    return v if isinstance(v, list) else []


def opts(lst):
    return [{"key": str(o.get("option") or chr(65 + i)), "html": o.get("text") or str(o.get("option") or "")} for i, o in enumerate(lst)]


def answers(q):
    out = [q.get("correct_answer")] + arr(q.get("correct_answers"))
    return list(dict.fromkeys(str(a) for a in out if a not in (None, "")))


def passage_html(p):
    if len(re.sub("<[^>]+>", "", p.get("content") or "")) > 200:
        return p["content"]
    paras = p.get("vocabs") or []
    return "".join("<p>" + " ".join(s["value"] for s in para.get("children") or []) + "</p>" for para in paras) or (p.get("content") or "")


def explain(q):
    return {"vi": q.get("explain") or "", "en": ""}


def groups_of(p, n):
    groups = []
    for s in sorted(p.get("question_sets") or [], key=lambda s: int(s.get("sort") or 0)):
        qtype = QTYPE.get(s.get("question_type"), "")
        gopts = opts(arr(s.get("options")))
        qs = []
        for q in sorted(s.get("questions") or [], key=lambda q: int(q.get("order") or 0)):
            n = int(q.get("order") or n + 1)
            item = {"key": f"q{n}", "number": n, "prompt_html": q.get("text") or "", "answer": answers(q), "explanation": explain(q)}
            if arr(q.get("options")):
                item["options"] = opts(arr(q.get("options")))
            qs.append(item)
        if qtype == "mcq_many":
            interaction = "multi_choice"
        elif any("options" in q for q in qs):
            interaction = "multi_choice" if any(len(q["answer"]) > 1 for q in qs) else "choice"
        elif gopts or qtype == "tfng":
            interaction = "select"
        else:
            interaction = "gap"
        if interaction == "select" and not gopts:
            gopts = TFNG
        groups.append({"key": f"g{s['id']}", "interaction": interaction, "question_type": qtype, "title": s.get("title") or "",
                       "instructions_html": s.get("description") or "", "content_html": s.get("content") or "",
                       "options": gopts, "questions": qs})
    for q in p.get("questions") or []:  # legacy format
        qs, interaction, qtype, gopts = [], "gap", "gap_fill", opts(arr(q.get("selection_option")))
        content = ""
        if q.get("gap_fill_in_blank"):
            interaction = "select" if gopts else "gap"
            for ans, num in re.findall(r"\{\[(.*?)\]\[(\d+)\]\}", q["gap_fill_in_blank"]):
                qs.append({"key": f"q{num}", "number": int(num), "prompt_html": "", "answer": [a.strip() for a in ans.split("|")][:1],
                           "accept": [a.strip() for a in ans.split("|")][1:], "explanation": explain(q)})
            content = re.sub(r"\{\[(.*?)\]\[(\d+)\]\}", r'<span class="mia-gap" data-q="q\2"></span>', q["gap_fill_in_blank"])
        elif arr(q.get("single_choice_radio")) or arr(q.get("mutilple_choice")):
            many = not arr(q.get("single_choice_radio"))
            choices = arr(q.get("mutilple_choice") if many else q.get("single_choice_radio"))
            interaction, qtype = ("multi_choice", "mcq_many") if many else ("choice", "mcq")
            n += 1
            qs.append({"key": f"q{n}", "number": n, "prompt_html": q.get("title") or "",
                       "options": [{"key": chr(65 + i), "html": o.get("text") or ""} for i, o in enumerate(choices)],
                       "answer": [chr(65 + i) for i, o in enumerate(choices) if o.get("correct")], "explanation": explain(q)})
        elif arr(q.get("selection")):
            interaction, qtype = "select", "tfng"
            gopts = gopts or TFNG
            for s in arr(q["selection"]):
                n += 1
                qs.append({"key": f"q{n}", "number": n, "prompt_html": s.get("text") or "", "answer": [s.get("answer")], "explanation": explain(q)})
        if not qs:
            continue
        n = max([n] + [x["number"] for x in qs])
        groups.append({"key": f"g{q.get('id')}", "interaction": interaction, "question_type": qtype, "title": q.get("title") or "" if not content else "",
                       "instructions_html": q.get("description") or "", "content_html": content, "options": gopts, "questions": qs})
    return groups, n


def envelope(skill, d):
    sections, extra, n, task = [], {}, 0, ""
    if skill in ("reading", "listening"):
        for i, p in enumerate(sorted(d.get("parts") or [], key=lambda p: int(p.get("sort") or 0)), 1):
            groups, n = groups_of(p, n)
            blocks = []
            if skill == "reading":
                blocks.append({"type": "html", "html": passage_html(p)})
            else:
                audio = p.get("file_id") or (d.get("listening") or {}).get("id")
                blocks.append({"type": "audio", "url": CMS + audio if isinstance(audio, str) and audio else "", "transcript_html": passage_html(p)})
            sections.append({"key": f"p{i}", "title": p.get("title") or f"Part {i}", "blocks": blocks, "groups": groups})
    elif skill == "writing":
        q = d.get("questions") or d.get("question") or [{}]
        q = q[0] if isinstance(q, list) else q
        task = str(d.get("writing_task_type") or "")
        blocks = [{"type": "html", "html": q.get("content_writing") or ""}]
        if q.get("writing_graph_image"):
            blocks.append({"type": "image", "url": CMS + q["writing_graph_image"], "alt": q.get("writing_graph_description") or ""})
        sections.append({"key": "task", "title": d.get("title") or "", "blocks": blocks, "groups": [
            {"key": "essay", "interaction": "essay", "question_type": "", "questions": [
                {"key": "essay", "number": 1, "prompt_html": "", "min_words": 250 if task == "2" else 150}]}]})
        extra = {"task": int(task or 1), "guide_html": q.get("instruction") or "",
                 "outline": [{"name": o.get("name", ""), "html": o.get("value", "")} for o in q.get("writing_logical_frame") or []]}
    elif skill == "speaking":
        task = str(d.get("speaking_part_type") or "")
        qs = [{"key": f"q{i}", "number": i, "prompt_html": q.get("title") or q.get("content") or "", "cue_card_html": q.get("description") or "",
               "time_limit": q.get("time_limit") or 60, "samples": q.get("sample_answers") or []} for i, q in enumerate(d.get("questions") or [], 1)]
        sections.append({"key": "speaking", "title": d.get("title") or "", "blocks": [],
                         "groups": [{"key": "g1", "interaction": "speech", "question_type": "", "questions": qs}]})
        extra = {"part": int(task or 1), "topic": (d.get("speaking_topic") or {}).get("title")}
    content = {"schema_version": 2, "sections": sections, "extra": extra}
    seconds = int(d.get("time") or 0)
    return {"source": f"youpass:{d['id']}", "title": (d.get("title") or "").strip(), "skill": skill, "program": "academic",
            "kind": "practice", "duration_sec": seconds * 60 if 0 < seconds <= 300 else seconds, "task": task, "content": content}


def usable(skill, env):
    qs = [q for s in env["content"]["sections"] for g in s["groups"] for q in g["questions"]]
    if not qs:
        return False
    if skill == "writing":  # the outline is optional; the task prompt is not
        return bool(env["content"]["sections"][0]["blocks"][0]["html"].strip())
    if skill in ("reading", "listening"):
        return all(q.get("answer") for q in qs)
    return True

