"""YouPass quiz JSON (licensed) -> Mia ingest envelope (content schema v2 + the v2.1 optional fields below).

v2.1 optional fields (renderer: mia-core/assets/exam-*.js; older items without them still render):
  block  {"type": "passage", "head_html": str, "paras": [[sentence, ...], ...]}      reading text split like YouPass
  block  {"type": "audio", "url", "transcript": [{"speaker", "s": [{"t", "from", "to"}]}], "transcript_html"}
  group  "display": radio | matrix | drag | input | dropdown      how a select/gap group is shown
  group  "max_select": int                                         multi choice limit
  question "evidence": {"section", "ranges": [[para, sentence, word_from, word_to]], "time": [from, to]}
  writing extra: task, prompt_html, guide_html, outline[], min_words, time_min
  speaking question: audio (examiner mp3), cue_card_html, think_sec, time_limit, samples[]

Media keep their source URL here; the ingest step copies them into the site's media library (mirror_media).
"""
import json, re

CMS = "https://cms.youpass.vn/assets/"
QTYPE = {"GAP_FILLING": "gap_fill", "NOTE_COMPLETION": "note_completion", "SINGLE_CHOICE": "mcq",
         "MULTIPLE_CHOICE_MANY": "mcq_many", "SINGLE_SELECTION": "tfng", "TABLE_SELECTION": "table_selection",
         "MATCHING_FEATURES": "matching_features", "MATCHING_ENDINGS": "matching_endings",
         "MATCHING_HEADINGS": "matching_heading", "MATCHING_HEADING": "matching_heading"}
TFNG = [{"key": v, "html": v} for v in ("TRUE", "FALSE", "NOT GIVEN")]
SKILL_TYPES = {1: "reading", 9: "reading", 2: "listening", 10: "listening", 3: "writing", 7: "writing", 4: "speaking", 8: "speaking"}


def arr(v):
    if isinstance(v, str):
        try:
            v = json.loads(v)
        except ValueError:
            return []
    return v if isinstance(v, list) else []


def obj(v):
    if isinstance(v, dict):
        return v
    if isinstance(v, str) and v.strip():
        for txt in (v, v.replace("'", '"').replace("None", "null").replace("True", "true").replace("False", "false")):
            try:
                o = json.loads(txt)
                return o if isinstance(o, dict) else {}
            except ValueError:
                pass
    return {}


def text(html):
    return re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", html or "")).strip()


def media_url(v):
    if not v or not isinstance(v, str):
        return ""
    return v if v.startswith("http") else CMS + v


def opts(lst):
    out = []
    for i, o in enumerate(lst):
        if isinstance(o, str):
            out.append({"key": o, "html": o})
            continue
        key = str(o.get("option") or o.get("key") or chr(65 + i)).strip()
        out.append({"key": key, "html": o.get("text") or o.get("html") or key})
    return out


def answers(q):
    out = [q.get("correct_answer")] + arr(q.get("correct_answers"))
    flat = []
    for a in out:
        if a in (None, ""):
            continue
        flat.append(str(a).strip())
    return list(dict.fromkeys(flat))


def explain(q):
    return {"vi": q.get("explain") or "", "en": ""}


def evidence(q, section):
    li = obj(q.get("locate_info"))
    ev = {}
    ranges = []
    for r in li.get("paragraph_ranges") or []:
        s, e = r.get("start") or {}, r.get("end") or {}
        if s.get("paragraph") is None:
            continue
        if s.get("paragraph") == e.get("paragraph") and s.get("sentence") == e.get("sentence"):
            ranges.append([int(s["paragraph"]), int(s.get("sentence") or 1), int(s.get("index") or 1), int(e.get("index") or 9999)])
        else:  # spans several sentences: keep each sentence whole
            p0, s0 = int(s["paragraph"]), int(s.get("sentence") or 1)
            p1, s1 = int(e.get("paragraph") or p0), int(e.get("sentence") or s0)
            ranges.append([p0, s0, int(s.get("index") or 1), 9999])
            if (p1, s1) != (p0, s0):
                ranges.append([p1, s1, 1, int(e.get("index") or 9999)])
    if ranges:
        ev["ranges"] = ranges
    t = li.get("time_ranges") or {}
    if isinstance(t, dict) and t.get("from") is not None:
        ev["time"] = [float(t["from"]), float(t.get("to") or t["from"])]
    elif q.get("listen_from") is not None:
        ev["time"] = [float(q["listen_from"]), float(q["listen_from"])]
    if ev:
        ev["section"] = section
    return ev


def paras_of(p):
    """YouPass vocabs tree: level 1 = paragraph, level 2 = sentence (listening sentences carry meta.from/to/speaker)."""
    out = []
    for para in p.get("vocabs") or []:
        sents = [c for c in para.get("children") or [] if (c.get("value") or "").strip()]
        out.append(sents)
    return out if any(out) else []


def transcript_has_text(tr):
    return any(p["s"] for p in tr)


def passage_block(p):
    paras = paras_of(p)
    content = p.get("content") or ""
    if not paras:
        return {"type": "html", "html": content}
    # Keep the short head of the HTML (title, subtitle, figures); the body text comes from the sentence tree.
    head = ""
    if len(text(content)) < 200 or len(text(content)) < 0.5 * sum(len(s["value"]) for ps in paras for s in ps):
        head = content
    return {"type": "passage", "head_html": head, "paras": [[s["value"].strip() for s in ps] for ps in paras]}


def transcript_of(p):
    paras = paras_of(p)
    out = []
    for ps in paras:
        if not ps:  # keep the slot: evidence ranges count paragraphs by position
            out.append({"speaker": "", "s": []})
            continue
        meta0 = ps[0].get("meta") or {}
        out.append({"speaker": meta0.get("speaker") or "",
                    "s": [{"t": s["value"].strip(), "from": (s.get("meta") or {}).get("from"), "to": (s.get("meta") or {}).get("to")} for s in ps]})
    return out


def display_for(qtype, gopts, content):
    keys = [o["key"].upper() for o in gopts]
    if qtype == "table_selection":
        return "matrix"
    if keys and set(keys) <= {"TRUE", "FALSE", "NOT GIVEN", "YES", "NO"}:
        return "radio"
    if gopts and ("gap-placeholder" in content or "mia-gap" in content or qtype.startswith("matching") or qtype == "note_completion"):
        return "drag"
    if gopts and all(len(k) <= 3 for k in keys) and all(o["html"] == o["key"] for o in gopts):
        return "radio"
    return "drag" if gopts else "input"


def gap_content(html):
    # <span class="gap-placeholder" data-question-id="gf_6">___</span> -> <span class="mia-gap" data-q="q6"></span>
    def rep(m):
        num = re.sub(r"\D", "", m.group(1))
        return f'<span class="mia-gap" data-q="q{num}"></span>'
    html = re.sub(r'<span[^>]*class="gap-placeholder"[^>]*data-question-id="([^"]*)"[^>]*>.*?</span>', rep, html or "", flags=re.S)
    return html


def groups_of(p, n, section):
    groups = []
    for s in sorted(p.get("question_sets") or [], key=lambda s: int(s.get("sort") or 0)):
        qtype = QTYPE.get(s.get("question_type"), (s.get("question_type") or "").lower())
        gopts = opts(arr(s.get("options")))
        content = gap_content(s.get("content") or "")
        qs = []
        for q in sorted(s.get("questions") or [], key=lambda q: int(q.get("order") or 0)):
            n = int(q.get("order") or n + 1)
            item = {"key": f"q{n}", "number": n, "prompt_html": q.get("text") or q.get("title") or "", "answer": answers(q),
                    "explanation": explain(q)}
            if arr(q.get("options")):
                item["options"] = opts(arr(q.get("options")))
            ev = evidence(q, section)
            if ev:
                item["evidence"] = ev
            qs.append(item)
        matching = gopts and (qtype.startswith("matching") or qtype == "note_completion" or "mia-gap" in content)
        if matching and qtype != "mcq_many":
            for q in qs:  # per-question copies of the shared box are not real choices
                q.pop("options", None)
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
        if qtype == "tfng" and any(o["key"].upper() == "YES" for o in gopts):
            qtype = "ynng"
        if qtype == "tfng" and gopts and not any(o["key"].upper() in ("TRUE", "YES") for o in gopts):
            qtype = "matching_information"
        g = {"key": f"g{s['id']}", "interaction": interaction, "question_type": qtype, "title": s.get("title") or "",
             "instructions_html": s.get("description") or "", "content_html": content, "options": gopts, "questions": qs}
        if interaction in ("select", "gap"):
            g["display"] = display_for(qtype, gopts, content) if interaction == "select" else ("drag" if gopts else "input")
        if s.get("option_title"):
            g["options_title"] = s["option_title"]
        if interaction == "multi_choice":
            g["max_select"] = int(s.get("max_selections") or 0) or max([len(q["answer"]) for q in qs] + [1])
        if s.get("allow_reuse") is False:
            g["unique"] = True
        groups.append(g)
    for q in p.get("questions") or []:  # legacy format
        qs, interaction, qtype, gopts = [], "gap", "gap_fill", opts(arr(q.get("selection_option")))
        content = ""
        if q.get("gap_fill_in_blank"):
            interaction = "select" if gopts else "gap"
            for ans, num in re.findall(r"\{\[(.*?)\]\[(\d+)\]\}", q["gap_fill_in_blank"]):
                alts = [a.strip() for a in ans.split("|")]
                item = {"key": f"q{num}", "number": int(num), "prompt_html": "", "answer": alts[:1], "accept": alts[1:], "explanation": explain(q)}
                ev = evidence(q, section)
                if ev:
                    item["evidence"] = ev
                qs.append(item)
            content = re.sub(r"\{\[(.*?)\]\[(\d+)\]\}", r'<span class="mia-gap" data-q="q\2"></span>', q["gap_fill_in_blank"])
            qtype = QTYPE.get(q.get("question_type"), qtype)
        elif arr(q.get("single_choice_radio")) or arr(q.get("mutilple_choice")):
            many = not arr(q.get("single_choice_radio"))
            choices = arr(q.get("mutilple_choice") if many else q.get("single_choice_radio"))
            interaction, qtype = ("multi_choice", "mcq_many") if many else ("choice", "mcq")
            n += 1
            item = {"key": f"q{n}", "number": n, "prompt_html": q.get("title") or "",
                    "options": [{"key": chr(65 + i), "html": o.get("text") or ""} for i, o in enumerate(choices)],
                    "answer": [chr(65 + i) for i, o in enumerate(choices) if o.get("correct")], "explanation": explain(q)}
            ev = evidence(q, section)
            if ev:
                item["evidence"] = ev
            qs.append(item)
            if many and len(item["answer"]) > 1:  # "Choose TWO letters" counts as two numbers
                n += len(item["answer"]) - 1
        elif arr(q.get("selection")):
            interaction = "select"
            qtype = QTYPE.get(q.get("question_type"), "tfng")
            gopts = gopts or TFNG
            for s in arr(q["selection"]):
                n += 1
                qs.append({"key": f"q{n}", "number": n, "prompt_html": s.get("text") or "", "answer": [s.get("answer")], "explanation": explain(q)})
        if not qs:
            continue
        n = max([n] + [x["number"] for x in qs])
        if qtype == "tfng" and any(o["key"].upper() == "YES" for o in gopts):
            qtype = "ynng"
        # Legacy single questions carry their prompt in "title": keep it on the question only, not as a group heading.
        g = {"key": f"g{q.get('id')}", "interaction": interaction, "question_type": qtype, "title": "" if content or interaction in ("choice", "multi_choice") else (q.get("title") or ""),
             "instructions_html": q.get("description") or "", "content_html": content, "options": gopts, "questions": qs}
        if interaction == "select":
            g["display"] = display_for(qtype, gopts, content)
        elif interaction == "gap":
            g["display"] = "input"
        groups.append(g)
    return groups, n


def tags_of(d):
    return [{"code": t.get("code") or "", "label": t.get("title") or ""} for t in d.get("tags") or [] if t.get("code")]


def envelope(skill, d):
    sections, extra, n, part = [], {}, 0, 0
    if skill in ("reading", "listening"):
        listening_audio = media_url((d.get("listening") or {}).get("id") if isinstance(d.get("listening"), dict) else d.get("listening"))
        for i, p in enumerate(sorted(d.get("parts") or [], key=lambda p: int(p.get("sort") or 0)), 1):
            key = f"p{i}"
            groups, n = groups_of(p, n, key)
            blocks = []
            if skill == "reading":
                blocks.append(passage_block(p))
            else:
                audio = media_url(p.get("file_id")) or listening_audio
                tr = transcript_of(p)
                b = {"type": "audio", "url": audio}
                if tr and transcript_has_text(tr):
                    b["transcript"] = tr
                elif p.get("transcription") and p["transcription"] not in ('""', "null"):
                    b["transcript_html"] = p["transcription"]
                elif len(text(p.get("content"))) > 200:
                    b["transcript_html"] = p["content"]
                if p.get("listen_from") is not None:
                    b["start"] = p["listen_from"]
                blocks.append(b)
                if p.get("content") and len(text(p["content"])) <= 200 and "<img" in p["content"]:
                    blocks.append({"type": "html", "html": p["content"]})
            part = part or int(p.get("passage") or 0)
            title = p.get("title") or (f"Passage {i}" if skill == "reading" else f"Part {i}")
            sections.append({"key": key, "title": title, "blocks": blocks, "groups": groups})
        if skill == "listening" and d.get("thumbnail"):
            extra["image"] = media_url(d["thumbnail"])
    elif skill == "writing":
        q = d.get("questions") or d.get("question") or [{}]
        q = q[0] if isinstance(q, list) and q else (q if isinstance(q, dict) else {})
        part = int(d.get("writing_task_type") or 0)
        prompt = q.get("content_writing") or ""
        blocks = [{"type": "html", "html": prompt}]
        if q.get("writing_graph_image"):
            blocks.append({"type": "image", "url": media_url(q["writing_graph_image"]), "alt": q.get("writing_graph_description") or ""})
        min_words = int(q.get("min_words") or 0) or (250 if part == 2 else 150)
        sections.append({"key": "task", "title": d.get("title") or "", "blocks": blocks, "groups": [
            {"key": "essay", "interaction": "essay", "question_type": "", "questions": [
                {"key": "essay", "number": 1, "prompt_html": q.get("title") or "", "min_words": min_words}]}]})
        extra = {"task": part or 1, "guide_html": q.get("instruction") or "", "min_words": min_words,
                 "time_min": int(q.get("time_limit") or 0) or (20 if part == 1 else 40),
                 "outline": [{"name": o.get("name", ""), "html": o.get("value", "")} for o in q.get("writing_logical_frame") or [] if o.get("value")]}
        samples = d.get("samples") or q.get("sample_answers") or []
        if samples:
            extra["samples"] = samples
    elif skill == "speaking":
        part = int(d.get("speaking_part_type") or 0)
        qs = []
        for i, q in enumerate(sorted(d.get("questions") or [], key=lambda q: int(q.get("sort") or 0)), 1):
            item = {"key": f"q{i}", "number": i, "prompt_html": q.get("title") or text(q.get("content")) or "",
                    "cue_card_html": q.get("description") or "", "time_limit": int(q.get("time_limit") or 0) or (120 if part == 2 else 45),
                    "think_sec": int(q.get("time_to_think") or 0) or (60 if part == 2 else 5), "samples": q.get("sample_answers") or []}
            if q.get("audio_url"):
                item["audio"] = media_url(q["audio_url"])
            qs.append(item)
        sections.append({"key": "speaking", "title": d.get("title") or "", "blocks": [],
                         "groups": [{"key": "g1", "interaction": "speech", "question_type": "", "questions": qs}]})
        topic = d.get("speaking_topic") or {}
        extra = {"part": part or 1, "topic": topic.get("title") or ""}
    content = {"schema_version": 2, "sections": sections, "extra": extra}
    if d.get("instruction"):
        extra["instruction_html"] = d["instruction"]
    minutes = int(d.get("time") or 0)
    kind = "full" if d.get("mock_test_id") and int(d.get("quiz_type") or 0) == 4 else "practice"
    return {"source": f"youpass:{d['id']}", "source_rev": d.get("date_updated") or "", "title": (d.get("title") or "").strip(),
            "skill": skill, "program": "academic", "kind": kind, "part": part,
            "duration_sec": minutes * 60 if 0 < minutes <= 300 else minutes, "task": str(part or ""),
            "thumbnail": media_url(d.get("thumbnail")), "tags": tags_of(d),
            "listed": int(d.get("quiz_type") or 0) == 3, "mock_test_id": d.get("mock_test_id"), "content": content}


def usable(skill, env):
    """Whether an envelope is complete enough to publish (problems -> draft with a reason)."""
    return not problems(skill, env)


def problems(skill, env):
    out = []
    secs = env["content"]["sections"]
    qs = [q for s in secs for g in s["groups"] for q in g["questions"]]
    if not env["title"]:
        out.append("no title")
    if not qs:
        out.append("no questions")
    if skill == "writing" and not text(secs[0]["blocks"][0]["html"]) and len(secs[0]["blocks"]) < 2:
        out.append("empty writing prompt")
    if skill in ("reading", "listening"):
        miss = [q["key"] for q in qs if not q.get("answer")]
        if miss:
            out.append("no answer: " + ",".join(miss[:8]))
        nums = [q["number"] for q in qs]
        if len(nums) != len(set(nums)):
            out.append("duplicate question numbers")
    if skill == "listening" and not all(b.get("url") for s in secs for b in s["blocks"] if b["type"] == "audio"):
        out.append("missing audio")
    if skill == "listening" and not any(b["type"] == "audio" for s in secs for b in s["blocks"]):
        out.append("no audio block")
    if skill == "reading" and not all(sum(len(t) for b in s["blocks"] for t in ([text(b.get("html"))] if b["type"] == "html" else [" ".join(sum(b.get("paras") or [], []))] if b["type"] == "passage" else [])) >= 400 for s in secs):
        out.append("empty passage")
    if skill == "speaking" and not all(text(q.get("prompt_html")) or text(q.get("cue_card_html")) for q in qs):
        out.append("empty speaking question")
    return out
