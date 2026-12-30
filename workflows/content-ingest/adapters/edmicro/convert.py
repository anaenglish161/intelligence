"""Edmicro data (licensed, scraped to a local folder) -> Mia ingest envelopes (content schema v2). Writes files only.

    python convert.py <edmicro-folder> [--wave 1] [--ids file.txt] [--out <folder>]

Reads index/import-list.csv (one row = one passage / section / task / exercise) and writes one JSON per test, plus
_report.csv with every part that could not be converted and why, and _check.csv with every answer whose own explanation
names another answer (a person decides; the answer is not changed). A part with any doubtful answer is refused, never
guessed. The question HTML is parsed and rebuilt: the source's styles, inputs and drag boxes are not copied.

How a question is read depends on its HTML, not on its template number (template 0 is used for several kinds):
  check boxes               multi_choice   answer = options[].isAnswer (answerSystem is empty)
  drop zones + item list    select/drag    answer = item value (position), turned into the item's letter
  radio table               select/matrix  answer = letter
  radio list                choice, or select for TRUE/FALSE/NOT GIVEN and YES/NO/NOT GIVEN
  text boxes                gap; select when every answer is a letter from a printed list
  options outside the HTML  choice         answer = options[].isAnswer (answerSystem is wrong here)
"""
import argparse, collections, copy, csv, html, json, re, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import lxml.html
from lxml import etree

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from validate import validate_envelope  # noqa: E402

KEEP = {"p", "br", "b", "strong", "i", "em", "u", "sup", "sub", "ul", "ol", "li", "table", "thead", "tbody", "tr", "td", "th",
        "h2", "h3", "h4", "blockquote", "img", "div", "span"}
DROP = {"style", "script", "noscript", "iframe", "ins", "input", "button", "label", "svg", "video", "audio", "object", "form", "link", "meta"}
BLOCK = {"p", "div", "li", "td", "th", "tr", "table", "h1", "h2", "h3", "h4", "br", "ul", "ol"}
BRAND = re.compile(r"\b(?:ed\s?micro|on\s?luyen|ôn\s?luyện\.vn|ielts[\s-]?fighter)(?:\.(?:vn|com|edu\.vn))?\b", re.I)
ADS = re.compile(r"adsbygoogle|googlesyndication|ieltstrainingonline", re.I)
TF, YN = ["TRUE", "FALSE", "NOT GIVEN"], ["YES", "NO", "NOT GIVEN"]
ROMAN = ["i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x", "xi", "xii", "xiii", "xiv", "xv"]


class Bad(Exception):
    """The part cannot be converted safely."""


# ---------- HTML ----------

def tree(s):
    return lxml.html.fragment_fromstring(re.sub(r"<!--.*?-->|<\?[^>]*>|</?o:p>", "", s or "", flags=re.S) or " ", create_parent="div")


def text(e):
    """Visible text on one line; block tags separate words."""
    if isinstance(e, str):
        e = tree(e)
    out = []

    def walk(n):
        if not isinstance(n.tag, str):
            return
        if n.tag in ("style", "script"):
            return
        if n.tag in BLOCK:
            out.append(" ")
        out.append(n.text or "")
        for c in n:
            walk(c)
            out.append(c.tail or "")
        if n.tag in BLOCK:
            out.append(" ")
    walk(e)
    return re.sub(r"[\s\u00a0\u2002\u2003\u200b\ufeff]+", " ", "".join(out)).strip()


def cls(e, name):
    return isinstance(e.tag, str) and name in (e.get("class") or "").split()


def by_class(e, *names):
    return [n for n in e.iter() if any(cls(n, x) for x in names)]


def remove(e):
    """Drop an element but keep the text after it."""
    p = e.getparent()
    if p is None:
        return
    if e.tail:
        prev = e.getprevious()
        if prev is not None:
            prev.tail = (prev.tail or "") + e.tail
        else:
            p.text = (p.text or "") + e.tail
    p.remove(e)


def replace(e, new):
    new.tail, e.tail = e.tail, None
    e.getparent().replace(e, new)


def inner(e):
    return (html.escape(e.text or "", quote=False) + "".join(etree.tostring(c, encoding="unicode", method="html") for c in e)).strip()


class Media:
    """Source URL -> local file, from media/manifest.json and img/."""

    def __init__(self, root):
        self.root = root
        self.files = {m["url"]: m["file"] for m in json.loads((root / "media/manifest.json").read_text(encoding="utf-8")) if m.get("file")}
        self.imgs = {p.stem: p.name for p in (root / "img").iterdir()}

    def ref(self, url, used):
        """Envelope URL mia-file:<folder>/<name>; push.py uploads the file and puts the site's URL in."""
        url = html.unescape((url or "").strip())
        if url.startswith("mia-img:"):
            name = self.imgs.get(url[8:48])
            f = f"img/{name}" if name else ""
        else:
            name = self.files.get(url) or self.files.get(url.replace(" ", "%20"))
            f = f"media/{name}" if name else ""
        if not f or not (self.root / f).is_file():
            raise Bad(f"missing file: {url[:80]}")
        used.add(f)
        return "mia-file:" + f


def clean(e, media, used):
    """Allowed tags only, no classes or styles, own image URLs. Keeps <span class="mia-gap" data-q>."""
    e = copy.deepcopy(e)
    for n in list(e.iter()):
        if n is e:
            continue
        if not isinstance(n.tag, str):
            remove(n)
        elif n.getparent() is None:
            continue
        elif n.tag in DROP:
            if n.tag == "label":
                n.drop_tag()
            else:
                remove(n)
        elif n.tag == "h1":
            n.tag = "h2"
        elif n.tag not in KEEP and not n.tag == "a":
            n.drop_tag()
        elif n.tag == "a":
            if ADS.search((n.get("href") or "") + (n.text_content() or "")):
                remove(n)
            else:
                n.drop_tag()
    for n in e.iter():
        if n is e or not isinstance(n.tag, str):
            continue
        old = dict(n.attrib)
        style = (old.get("style") or "").lower().replace(" ", "")
        n.attrib.clear()
        if n.tag == "span" and old.get("class") == "mia-gap":
            n.set("class", "mia-gap")
            n.set("data-q", old["data-q"])
        elif n.tag == "img":
            n.set("src", media.ref(old.get("src"), used))
            n.set("alt", BRAND.sub("", old.get("alt") or "").strip())
        elif n.tag in ("td", "th"):
            for a in ("colspan", "rowspan"):
                if (old.get(a) or "1").isdigit() and old.get(a, "1") != "1":
                    n.set(a, old[a])
            n.set("style", "padding: 8px 12px;")
        elif n.tag == "table":
            if old.get("border") != "0" and "border:none" not in style:
                n.set("border", "1")
            n.set("style", "border-collapse: collapse; width: 100%;")
        elif "text-align:center" in style or old.get("align") == "center":
            n.set("style", "text-align: center;")
    for n in list(e.iter("span")):
        if not n.attrib and n is not e:
            n.drop_tag()
    changed = True
    while changed:  # empty wrappers left by the source editor
        changed = False
        for n in list(e.iter("div", "p", "b", "strong", "i", "em", "u", "h2", "h3", "h4", "ul", "ol", "li")):
            if n is not e and n.getparent() is not None and not len(n) and not (n.text or "").replace("\u00a0", " ").strip():
                remove(n)
                changed = True
    out = re.sub(r"[ \t\r\n]+", " ", inner(e).replace("\u00a0", " ").replace("&nbsp;", " ")).strip()
    out = re.sub(r"(?:<br>\s*){3,}", "<br><br>", out)
    return BRAND.sub("", out)


# ---------- questions ----------

def gap_span(key):
    s = lxml.html.Element("span")
    s.set("class", "mia-gap")
    s.set("data-q", key)
    return s


def item_list(q):
    """Choices of a drag question: [(value, letter or '', element)]."""
    out = []
    for n in q.iter():
        if cls(n, "item") and n.get("value") is not None:
            t = text(n)
            m = re.match(r"^([A-Z]|[ivx]{1,5})\s*[.):]\s+(?=\S)", t) or (re.match(r"^([A-Z])\s+(?=\S)", t) if n.get("value").strip() == t[:1] else None)
            out.append([n.get("value").strip(), m.group(1) if m else "", t[m.end():] if m else t, n])
    return out


def lettered(items, roman=False):
    """Give every choice its printed letter; if they are not all printed, number them in order."""
    keys = [i[1] for i in items]
    if not all(keys) or len(set(keys)) != len(keys):
        if any(keys) and len([k for k in keys if k]) > len(keys) / 2:
            raise Bad("half of the choices have letters")
        keys = ROMAN if roman else [chr(65 + i) for i in range(26)]
        if len(items) > len(keys):
            raise Bad("too many choices")
        return [(v, keys[i], BRAND.sub("", t if not k else t)) for i, (v, k, t, _) in enumerate(items)]
    return [(v, k, t) for v, k, t, _ in items]


def answer_lists(q):
    out = [[str(a).strip() for a in d.get("answerSystem") or [] if str(a).strip()] for d in q.get("dataAnswer") or []]
    if not any(out):
        out = [[a.strip() for a in str(x).split("[-]") if a.strip()] for x in q.get("answerFreeText") or []]
    return out


def split_explain(raw, numbers, clean_fn):
    """One explanation per blank when the source numbers them; otherwise the whole text on each blank."""
    whole = clean_fn(raw)
    if len(numbers) < 2:
        return [whole] * len(numbers)
    for base in (numbers[0], 1):
        marks, pos = [], 0
        for i in range(len(numbers)):
            m = re.compile(r"(?:^|<br>|<p[^>]*>|</p>|<div[^>]*>|<li>)\s*(?:<br>\s*)*(?:<(?:strong|b|em|i|u)>\s*)*(?:Câu|Question|Q|Chỗ trống)?\s*%d\s*[.):\s]" % (base + i), re.I).search(whole, pos)
            if not m:
                break
            marks.append(m.start())
            pos = m.end()
        if len(marks) == len(numbers):
            cuts = marks + [len(whole)]
            parts = [whole[cuts[i]:cuts[i + 1]] for i in range(len(numbers))]
            fixed = [inner(tree(p)) for p in parts]  # close tags cut in half
            if all(len(text(p)) > 3 for p in fixed):
                return fixed
    return [whole] * len(numbers)


def letter_box(q):
    """'A. some text' lines printed next to the blanks -> {letter: text}, only when they run A, B, C…"""
    lines = []
    for n in q.iter():
        if isinstance(n.tag, str) and n.tag in ("p", "div", "li", "td"):
            for chunk in re.split(r"<br\s*/?>|</(?:p|div|li|td|tr)>", inner(n)):
                lines.append(text(chunk))
    best = {}
    for ln in lines:
        m = re.match(r"^([A-Z])\s*[.):]?\s+(\S.*)$", ln)
        if m and len(m.group(2)) < 160 and m.group(1) == chr(65 + len(best)) and "mia-gap" not in ln:
            best[m.group(1)] = m.group(2)
    return best if len(best) >= 3 else {}


def strip_lead(q, *names):
    """Take the instruction line(s) out of the question and return them."""
    out = []
    for n in list(q.iter()):
        if any(cls(n, x) for x in names) and n.getparent() is not None and not any(True for _ in n.iter("input")) and not by_class(n, "drop-zone", "mia-gap", "item"):
            keep = copy.deepcopy(n)
            keep.tail = None
            out.append(keep)
            remove(n)
    return out


def wrap(nodes):
    d = lxml.html.Element("div")
    d.extend(nodes)
    return d


INSTR = ("description-question", "question-description", "subtitle", "sub-title")


class Part:
    """Turns the questions of one part into groups."""

    def __init__(self, media, first):
        self.media, self.used, self.n, self.groups, self.heads = media, set(), first - 1, [], []

    def cl(self, e):
        return clean(tree(e) if isinstance(e, str) else e, self.media, self.used)

    def take(self, k=1):
        self.n += k
        return self.n - k + 1

    def explain(self, q, numbers):
        return split_explain(q.get("explain") or "", numbers, self.cl)

    def add(self, g, instr):
        """Append a group, or join it to the previous one when it continues the same set."""
        g["instructions_html"] = instr
        last = self.groups[-1] if self.groups else None
        joins = g["interaction"] == "choice" or g.get("display") == "radio"
        if last and joins and all(last.get(k) == g.get(k) for k in ("interaction", "question_type", "display", "options")) and (not instr or instr == last["instructions_html"]):
            last["questions"] += g["questions"]
            return
        g["key"] = f"g{len(self.groups) + 1}"
        self.groups.append(g)

    def question(self, q, zones):
        t = tree(q.get("question"))
        radios = [n for n in t.iter("input") if n.get("type") == "radio"]
        checks = [n for n in t.iter("input") if n.get("type") == "checkbox"]
        texts = [n for n in t.iter("input", "textarea") if n.get("type") not in ("radio", "checkbox", "hidden", "button")]
        items = item_list(t)
        if q.get("typeAnswer") == 0 or (q.get("typeAnswer") == 5 and not (radios or checks or texts or items) and q.get("options") and len(q["options"]) > 1):
            return self.plain_choice(q, t)
        if checks:
            return self.multi(q, t, checks)
        if items and not radios:
            return self.drag(q, t, items, zones)
        if radios:
            names = collections.Counter(r.get("name") for r in radios)
            return self.matrix(q, t, radios) if by_class(t, "divTableRow") or len(names) > 1 or t.find(".//table") is not None else self.radio(q, t, radios)
        if texts:
            return self.gaps(q, t, texts)
        raise Bad(f"unknown question form {q.get('typeAnswer')}/{q.get('template')}")

    def plain_choice(self, q, t):
        opts = q.get("options") or []
        right = [i for i, o in enumerate(opts) if o.get("isAnswer")]
        if len(opts) < 2 or not right:
            raise Bad("no answer")
        if len(right) == len(opts):
            raise Bad("every choice is marked right")
        o = [{"key": chr(65 + i), "html": re.sub(r"^<p>(.*)</p>$", r"\1", self.cl(x.get("content") or "")) if (x.get("content") or "").strip() else ""} for i, x in enumerate(opts)]
        if not all(x["html"] for x in o):
            raise Bad("empty choice")
        instr = ""
        for em in t.iter("em", "i", "strong", "b"):
            s = text(em)
            if re.match(r"(mark the letter|choose|chọn|select|circle)", s, re.I) and len(s) < 200 and s != text(t):
                instr = "<p>" + html.escape(s, quote=False) + "</p>"
                remove(em)
                break
        n = self.take(len(right) if len(right) > 1 else 1)
        item = {"key": f"q{n}", "number": n, "prompt_html": self.cl(t), "options": o, "answer": [o[i]["key"] for i in right], "explanation": {"vi": self.explain(q, [n])[0], "en": ""}}
        if not text(item["prompt_html"]) and "<img" not in item["prompt_html"]:
            title = q.get("title") or ""
            if re.match(r"^\s*(c[âa]u|question)\s*\d+\s*$", title, re.I) or not title:
                title = "" if instr else title
            item["prompt_html"] = html.escape(title, quote=False)
            if not title and not instr:
                raise Bad("empty prompt")
        labels = [text(x["html"]).upper() for x in o]
        if len(right) == 1 and labels in (TF, YN):
            item.pop("options")
            item["answer"] = [labels[right[0]]]
            return self.add(self.truth(labels, [item]), instr)
        g = {"interaction": "multi_choice" if len(right) > 1 else "choice", "question_type": "mcq_many" if len(right) > 1 else "mcq", "title": "", "content_html": "", "options": [], "questions": [item]}
        if len(right) > 1:
            g["max_select"] = len(right)
        self.add(g, instr)

    def truth(self, labels, qs):
        return {"interaction": "select", "question_type": "tfng" if labels[0] == "TRUE" else "ynng", "display": "radio", "title": "", "content_html": "",
                "options": [{"key": x, "html": x} for x in labels], "questions": qs}

    def split_prompt(self, t):
        """What is left once the choices are gone: instruction and prompt."""
        lead = strip_lead(t, *INSTR)
        titles = by_class(t, "title", "accordion-title")
        titles = [x for x in titles if text(x)]
        if titles:
            prompt = copy.deepcopy(wrap([copy.deepcopy(x) for x in titles]))
            for x in titles:
                if x.getparent() is not None:
                    remove(x)
            return self.cl(wrap(lead + [t])) if text(t) or t.find(".//img") is not None else self.cl(wrap(lead)), self.cl(prompt)
        if text(t):
            return self.cl(wrap(lead)), self.cl(t)
        return "", self.cl(wrap(lead))

    def radio(self, q, t, radios):
        opts, vals = [], []
        for r in radios:
            box = r.getparent()
            while box is not None and not cls(box, "item") and box.tag != "label" and box is not t:
                box = box.getparent()
            if box is None or box is t:
                raise Bad("choice without a label")
            if box.tag == "label" and cls(box.getparent(), "item"):
                box = box.getparent()
            vals.append((r.get("value") or "").strip())
            opts.append((text(box), self.cl(box)))
            box.set("data-gone", "1")
        for n in [n for n in t.iter() if isinstance(n.tag, str) and n.get("data-gone")]:
            remove(n)
        ans = answer_lists(q)
        if len(ans) != 1 or not ans[0] or len(set(vals)) != len(vals) or any(a not in vals for a in ans[0]) or len(set(ans[0])) != 1:
            raise Bad(f"answer {ans} not among choices {vals}")
        i = vals.index(ans[0][0])
        instr, prompt = self.split_prompt(t)
        n = self.take()
        item = {"key": f"q{n}", "number": n, "prompt_html": prompt, "explanation": {"vi": self.explain(q, [n])[0], "en": ""}}
        labels = [re.sub(r"\s+", " ", re.sub(r"^[A-C]\s*[.)]\s*", "", o[0])).strip().upper() for o in opts]
        if sorted(labels) in (sorted(TF), sorted(YN)):
            item["answer"] = [labels[i]]
            return self.add(self.truth(TF if "TRUE" in labels else YN, [item]), instr)
        o = []
        for j, (plain, rich) in enumerate(opts):
            rich = re.sub(r"^((?:<[^>]+>)*)\s*%s\s*[.)]\s+" % chr(65 + j), r"\1", rich)
            if not plain and "<img" not in rich:
                raise Bad("empty choice")
            o.append({"key": chr(65 + j), "html": rich})
        if not text(prompt) and "<img" not in prompt:
            raise Bad("empty prompt")
        item.update(options=o, answer=[chr(65 + i)])
        self.add({"interaction": "choice", "question_type": "mcq", "title": "", "content_html": "", "options": [], "questions": [item]}, instr)

    def multi(self, q, t, checks):
        keys, opts = [], []
        right = [i for i, o in enumerate(q.get("options") or []) if o.get("isAnswer")]
        if len(checks) != len(q.get("options") or []) or not right:
            raise Bad("check boxes do not match the stored choices")
        for j, c in enumerate(checks):
            box = c.getparent()
            while not cls(box, "answer-item") and not cls(box, "item") and box is not t:
                box = box.getparent()
            if box is t:
                raise Bad("choice without a label")
            k = (c.get("value") or "").strip()
            if k != str(q["options"][j].get("content") or k).strip():
                raise Bad("check box order differs from the stored choices")
            letter = k if re.fullmatch(r"[A-Z]", k) else chr(65 + j)
            keys.append(letter)
            opts.append({"key": letter, "html": re.sub(r"^((?:<[^>]+>)*)\s*%s\s*[.):]\s*" % letter, r"\1", self.cl(box))})
            box.set("data-gone", "1")
        for n in [n for n in t.iter() if isinstance(n.tag, str) and n.get("data-gone")]:
            remove(n)
        amount = [int(n.get("chooseamount")) for n in t.iter() if isinstance(n.tag, str) and (n.get("chooseamount") or "").isdigit()]
        if amount and amount[0] != len(right):
            raise Bad(f"asks for {amount[0]} answers, has {len(right)}")
        if not all(text(o["html"]) for o in opts):
            raise Bad("empty choice")
        instr, prompt = self.split_prompt(t)
        n = self.take(len(right))
        self.add({"interaction": "multi_choice", "question_type": "mcq_many", "title": "", "content_html": "", "options": [], "max_select": len(right), "questions": [
            {"key": f"q{n}", "number": n, "prompt_html": prompt or instr, "options": opts, "answer": [keys[i] for i in right], "explanation": {"vi": self.explain(q, [n])[0], "en": ""}}]}, instr if prompt else "")

    def matrix(self, q, t, radios):
        rows = collections.OrderedDict()
        for r in radios:
            row = r.getparent()
            while row is not None and not cls(row, "divTableRow") and row.tag != "tr":
                row = row.getparent()
            if row is None:
                raise Bad("radio outside a table row")
            rows.setdefault(row, []).append((r.get("value") or "").strip())
        ans = answer_lists(q)
        cols = list(rows.values())
        if len(ans) != len(rows) or any(not a for a in ans):
            raise Bad(f"{len(rows)} rows, {len(ans)} answers")
        if any(c != cols[0] for c in cols) or len(set(cols[0])) != len(cols[0]) or any(x not in cols[0] for a in ans for x in a):
            raise Bad("table columns differ")
        first = next(iter(rows))
        head = None
        for n in t.iter():
            if n is first:
                break
            if cls(n, "divTableHeading") or n.tag == "thead" or (n.tag == "tr" and n not in rows) or (cls(n, "divTableRow") and n not in rows):
                head = n if head is None else head
        labels = [text(c) for c in (head.iter() if head is not None else []) if isinstance(c.tag, str) and (c.tag in ("td", "th") or cls(c, "divTableHead") or cls(c, "divTableCell"))][-len(cols[0]):]
        keys = cols[0]
        if not all(re.fullmatch(r"[A-Z]", k) for k in keys):  # values 1, 2, 3…: use the printed column heads
            if len(labels) != len(keys) or not all(labels) or len(set(labels)) != len(labels):
                raise Bad("table without column names")
            conv = dict(zip(keys, labels if all(len(x) <= 12 for x in labels) else [chr(65 + i) for i in range(len(keys))]))
        else:
            conv = {k: k for k in keys}
        n0 = self.take(len(rows))
        ex = self.explain(q, list(range(n0, n0 + len(rows))))
        box = {i[0]: i[2] for i in item_list(t)}
        if set(box) == set(keys) and all(box.values()):  # list of people: Mia shows the names next to the letters
            for *_, n in item_list(t):
                remove(n)
        else:
            box = {}
        qs = []
        for i, row in enumerate(list(rows)):
            cells = [c for c in row if isinstance(c.tag, str) and not any(True for _ in c.iter("input")) and (text(c) or c.find(".//img") is not None)]
            if not cells:
                raise Bad("table row without text")
            prompt = re.sub(r"^((?:<[^>]+>)*)\s*%d\s*[.)]\s*" % (n0 + i), r"\1", " ".join(self.cl(c) for c in cells))
            if len({conv[x] for x in ans[i]}) != 1:
                raise Bad("two answers for one row")
            qs.append({"key": f"q{n0 + i}", "number": n0 + i, "prompt_html": prompt, "answer": [conv[ans[i][0]]], "explanation": {"vi": ex[i], "en": ""}})
        for row in rows:
            remove(row)
        if head is not None and head.getparent() is not None:
            remove(head)
        o = [{"key": conv[k], "html": box.get(conv[k]) or (labels[i] if len(labels) == len(keys) and labels[i] else conv[k])} for i, k in enumerate(keys)]
        if sorted(x["key"].upper() for x in o) in (sorted(TF), sorted(YN)):
            for x in qs:
                x["answer"] = [x["answer"][0].upper()]
            return self.add(self.truth(TF if "TRUE" in {x["key"].upper() for x in o} else YN, qs), self.cl(t))
        self.add({"interaction": "select", "question_type": "table_selection", "display": "matrix", "title": "", "content_html": "", "options": [{"key": x["key"], "html": html.escape(box.get(x["key"], x["key"]), quote=False)} for x in o], "questions": qs}, self.cl(t))

    def drag(self, q, t, items, zones):
        ans = answer_lists(q)
        own = by_class(t, "drop-zone")
        heading = not own and len(zones) >= len(ans) > 0
        opts = lettered(items, roman=heading)
        val = {v: k for v, k, _ in opts}
        if len(val) != len(opts):
            raise Bad("two choices with the same number")
        if any(not a or any(x not in val for x in a) for a in ans):
            raise Bad("answer is not one of the choices")
        if not heading and len(own) != len(ans):
            raise Bad(f"{len(own)} drop zones, {len(ans)} answers")
        if heading and len(zones) != len(ans):
            raise Bad(f"{len(zones)} drop zones in the passage, {len(ans)} answers")
        n0 = self.take(len(ans))
        nums = list(range(n0, n0 + len(ans)))
        ex = self.explain(q, nums)
        for _, _, _, n in items:
            remove(n)
        qs = [{"key": f"q{n}", "number": n, "prompt_html": "", "answer": [val[a[0]]], "explanation": {"vi": ex[i], "en": ""}} for i, (n, a) in enumerate(zip(nums, ans))]
        for x, a in zip(qs, ans):
            if len(a) > 1:
                x["accept"] = [val[y] for y in a[1:]]
        g = {"interaction": "select", "display": "drag", "title": "", "content_html": "", "options": [{"key": k, "html": html.escape(x, quote=False)} for _, k, x in opts], "questions": qs}
        if any(not text(o["html"]) for o in g["options"]):
            raise Bad("choice is only an image")
        if heading:
            for x, label in zip(qs, zones):
                x["prompt_html"] = label
            g["question_type"] = "matching_heading"
            return self.add(g, self.cl(t))
        for z, x in zip(own, qs):
            tail = text(z)
            s = gap_span(x["key"])
            replace(z, s)
            if tail:  # the source left the full stop inside the box
                s.tail = tail + (s.tail or "")
        lead = strip_lead(t, *INSTR)
        if not lead:
            titles = [x for x in by_class(t, "title") if text(x) and not by_class(x, "mia-gap")]
            lead = [copy.deepcopy(titles[0])] if titles else []
            if titles:
                lead[0].tail = None
                remove(titles[0])
        zone_rows = by_class(t, "zone-item")
        g["question_type"] = "matching_endings" if zone_rows and len(zone_rows) == len(ans) else "note_completion"
        g["content_html"] = self.cl(t)
        self.add(g, self.cl(wrap(lead)))

    def gaps(self, q, t, texts):
        ans = answer_lists(q)
        if len(ans) != len(texts) or any(not a for a in ans):
            raise Bad(f"{len(texts)} blanks, {len(ans)} answers")
        n0 = self.take(len(ans))
        nums = list(range(n0, n0 + len(ans)))
        ex = self.explain(q, nums)
        letters = all(len(a) == 1 and re.fullmatch(r"[A-Z]", a[0]) for a in ans) and len(ans) > 1
        box = letter_box(t) if letters else {}
        for n, inp in zip(nums, texts):
            replace(inp, gap_span(f"q{n}"))
        qs = []
        for i, (n, a) in enumerate(zip(nums, ans)):
            x = {"key": f"q{n}", "number": n, "prompt_html": "", "answer": a[:1], "explanation": {"vi": ex[i], "en": ""}}
            if len(a) > 1:
                x["accept"] = a[1:]
            qs.append(x)
        lead = strip_lead(t, *INSTR)
        g = {"interaction": "gap", "question_type": "gap_fill", "display": "input", "title": "", "options": [], "questions": qs}
        m = re.search(r"\bA\s*[-–—]\s*([B-Z])\b", text(wrap([copy.deepcopy(x) for x in lead])) + " " + text(t)) if letters else None
        top = max(a[0] for a in ans) if letters else ""
        if letters and (box or m) and top <= (max(box) if box else m.group(1)):
            keys = sorted(box) if box else [chr(c) for c in range(65, ord(m.group(1)) + 1)]
            g.update(interaction="select", question_type="note_completion" if box else "table_selection", display="dropdown", options=[{"key": k, "html": html.escape(box.get(k, k), quote=False)} for k in keys])
        g["content_html"] = self.cl(t)
        self.add(g, self.cl(wrap(lead)))


# ---------- parts ----------

def leaf(node, mats, qs):
    if isinstance(node, list):
        for x in node:
            leaf(x, mats, qs)
    elif isinstance(node, dict):
        if "dataMaterial" in node or "dataStandard" in node:
            if node.get("dataMaterial"):
                mats.append(node["dataMaterial"])
                qs += node["dataMaterial"].get("data") or []
            if node.get("dataStandard"):
                qs.append(node["dataStandard"])
        elif "data" in node:
            leaf(node["data"], mats, qs)


def node_of(root, pid):
    key, _, p = pid.partition("#")
    kind, i = key.split(":")
    c = json.loads((root / "data" / kind / f"{i}.json").read_text(encoding="utf-8")).get("content") or {}
    if not p:
        return c.get("data") or []
    k, no = p[0], int(p[1:]) - 1
    main = {"L": "sectionListening", "R": "sectionReading", "W": "sectionWriting"}.get(k)
    data = (c.get(main) or {}).get("data") or [] if main else []
    if data:
        return data[no]
    want = {"W": (9,), "S": (5, 8)}.get(k)
    for s in c.get("sections") or []:
        ty = s.get("typeSection")
        if (ty in want if want else ty not in (1, 2, 3, 5, 8, 9)):
            if no < len(s.get("data") or []):
                return s["data"][no]
    raise Bad("part not found")


def zone_labels(t):
    """Matching headings: remove the drop zones from the passage; return the paragraph label after each."""
    out = []
    for i, z in enumerate(by_class(t, "drop-zone")):
        seen, label = False, ""
        for n in t.iter():
            if n is z:
                seen = True
            elif seen and isinstance(n.tag, str) and n.tag in ("p", "div") and not cls(n, "drop-zone") and text(n) and not by_class(n, "drop-zone"):
                m = re.match(r"^(?:(Section|Paragraph)\s+)?([A-Z])(?=[\s.:)]|$)", text(n))
                label = f"{(m.group(1) or 'Paragraph').capitalize()} {m.group(2)}" if m else ""
                break
        out.append(label)
    if out and (not all(out) or len(set(out)) != len(out)):
        out = [f"Paragraph {i + 1}" for i in range(len(out))]
    for z in by_class(t, "drop-zone"):
        remove(z)
    return out


GENERIC = re.compile(r"^(?:\W|cambridge|ielts|listening|reading|writing|speaking|test|full\s?test|đề|tháng|quý|part|section|passage|task|practice|exercise|bài|january|february|march|april|may|june|july|august|september|october|november|december|forecast|minitest|final|review|unit|luyện tập|\d|[ivx]+\b)+$", re.I)
NOT_TITLE = re.compile(r"\bwords?\b|^(one|two|three|four|five|six|seven)$|you should spend|reading passage|complete the|choose|write|answer the|questions?\b|look at|do the following|match|label", re.I)


def content_title(trees):
    for t in trees:
        for n in t.iter("h1", "h2", "h3", "strong", "b", "p", "div"):
            centred = n.tag in ("h1", "h2", "h3") or cls(n, "title") or "center" in (n.get("style") or "") + (n.get("align") or "") or n.tag in ("strong", "b")
            s = text(n) if centred else ""
            if 4 <= len(s) <= 90 and not NOT_TITLE.search(s) and not GENERIC.match(s) and not s.endswith("?") and not re.match(r"^(section|paragraph)?\s*[A-Z]\b[.:)]?$", s, re.I) and re.search(r"[A-Za-z]{3}", s):
                return re.sub(r"\s*\*+$", "", s)
    return ""


TITLES = json.loads((Path(__file__).parent / "titles.json").read_text(encoding="utf-8"))  # parts the source left untitled
ANSWERS = json.loads((Path(__file__).parent / "answers.json").read_text(encoding="utf-8"))  # wrong keys in the source, checked against the passage


def title_of(row, trees):
    raw = re.sub(r"\s+", " ", BRAND.sub("", row["title"] or "")).strip(" -")
    own = TITLES.get(row["id"]) or content_title(trees)
    m = re.match(r"^(\d+)/(\d+)$", row["cambridge"].split(" ")[0]) if row["cambridge"] else None
    part = re.search(r"#[LRWS](\d+)$", row["id"])
    unit = {"listening": "Part", "reading": "Passage", "writing": "Task"}.get(row["skill"], "Part")
    where = f"{unit} {part.group(1)}" if part else ""
    if m:
        return f"[C{m.group(1)}T{m.group(2)}] - {own or where}"
    if not raw or GENERIC.match(raw):
        return " - ".join(x for x in (own, raw, "" if own else where) if x)
    return raw


def answered(p):
    return sum(len(q["answer"]) if g["interaction"] == "multi_choice" else 1 for g in p.groups for q in g["questions"])


def convert(root, media, row):
    skill = {"language": "grammar", "other": "writing"}.get(row["skill"], row["skill"])
    mats, qs = [], []
    leaf(node_of(root, row["id"]), mats, qs)
    if not qs:
        raise Bad("no questions")
    src = "edmicro:" + row["id"].split(":", 1)[1].replace("#", "-").lower()
    env = {"source": src, "source_rev": "", "title": "", "skill": skill, "program": "general" if row["track"] == "GT" else "academic", "kind": "practice",
           "part": 0, "duration_sec": 0, "task": "", "listed": True, "tags": [{"code": "SRC-EDMICRO", "label": "Edmicro"}], "publish": False}
    if skill == "speaking":
        return speaking(media, row, qs, env)
    if skill == "writing":
        return [writing(media, row, mats, qs, env)]
    first = qs[0].get("indexStart")
    first = int(first) + 1 if row["id"].startswith("exam:") and skill in ("reading", "listening") and str(first or "0").isdigit() else 1
    p = Part(media, first)
    blocks, zones, trees = [], [], []
    for m in mats:
        t = tree(m.get("contentHtml"))
        trees.append(t)
        z = zone_labels(t)
        zones += z
        body = p.cl(t)
        if skill == "listening" or m.get("urlMedia"):
            if m.get("urlMedia"):
                blocks.append({"type": "audio", "url": media.ref(m["urlMedia"], p.used), "transcript_html": body})
            elif body:
                blocks.append({"type": "html", "html": body})
        elif body:
            blocks.append({"type": "html", "html": body})
    if any(re.search(r"\.(mp3|wav|m4a)$", str(q.get("contentMedia") or ""), re.I) for q in qs):
        for u in dict.fromkeys(q["contentMedia"] for q in qs if q.get("contentMedia")):
            blocks.append({"type": "audio", "url": media.ref(u, p.used), "transcript_html": ""})
    elif skill == "listening" and not any(b["type"] == "audio" for b in blocks):
        raise Bad("no audio")
    if skill == "reading" and sum(len(text(b.get("html") or "")) for b in blocks) < 200:
        raise Bad("no passage")
    for i, q in enumerate(qs):
        try:
            p.question(q, zones)
        except Bad as e:
            raise Bad(f"question {i + 1}: {e}") from None
    env["title"] = title_of(row, trees if skill == "reading" else [tree(q.get("question")) for q in qs])
    no = re.search(r"#[LR](\d+)$", row["id"])
    env["part"] = int(no.group(1)) if no else 0
    env["task"] = str(env["part"] or "")
    count = answered(p)
    env["duration_sec"] = 1200 if skill == "reading" else 600 if skill == "listening" else max(300, min(1800, count * 45))
    for g in p.groups:
        ns = [q["number"] for q in g["questions"]]
        end = ns[-1] + (len(g["questions"][-1]["answer"]) - 1 if g["interaction"] == "multi_choice" else 0)
        g["title"] = f"Questions {ns[0]}-{end}" if end > ns[0] else f"Question {ns[0]}"
    label = {"reading": "Passage", "listening": "Part"}.get(skill, "Part")
    env["content"] = {"schema_version": 2, "sections": [{"key": "p1", "title": re.sub(r"^\[[^\]]*\] - ", "", env["title"]) or f"{label} {env['part'] or 1}", "blocks": blocks, "groups": p.groups}], "extra": {"course": row["course"]}}
    for g in p.groups:
        for q in g["questions"]:
            q["answer"] = ANSWERS.get(src, {}).get(str(q["number"]), q.get("answer"))
    env["files"] = sorted(p.used)
    return [env]


def writing(media, row, mats, qs, env):
    if len(qs) != 1:
        raise Bad(f"{len(qs)} writing questions in one part")
    used = set()
    q = qs[0]
    if q.get("typeAnswer") not in (3, 7):
        raise Bad("not an essay question")
    t = tree(q.get("question"))
    prompt = clean(t, media, used)
    if len(text(prompt)) < 20:
        raise Bad("empty writing prompt")
    s = text(prompt).lower()
    no = re.search(r"#W([12])$", row["id"])
    task = 1 if re.search(r"150 words|task 1|summari[sz]e the information|20 minutes", s) else 2 if re.search(r"250 words|task 2|40 minutes", s) else int(no.group(1)) if no else 0
    if not task:  # short practice prompts: a figure to describe is Task 1
        task = 1 if "<img" in prompt or re.search(r"\b(chart|graph|table|diagram|maps?)\b", s) else 2
    env.update(task=str(task), part=task, duration_sec=1200 if task == 1 else 2400)
    words = 150 if task == 1 else 250
    env["title"] = title_of(row, [])
    if not TITLES.get(row["id"]) and (env["title"].endswith(f"Task {task}") or GENERIC.match(re.sub(r"^\[[^\]]*\]", "", env["title"]))):
        topic = re.sub(r"^.*?(?:following topic|on this task|task\s*[12])\s*[:.]?\s*", "", re.sub(r"^.*following topic", "following topic", text(prompt), flags=re.I | re.S), flags=re.I | re.S)
        short = re.split(r"(?<=\w)[.?!](?:\s|$)", topic)[0]
        short = short if len(short) <= 90 else short[:90].rsplit(" ", 1)[0] + "…"
        env["title"] = re.sub(r"(?: - )?Task \d$", "", env["title"]).strip(" -") + " - " + short
    extra = {"task": task, "min_words": words, "time_min": 20 if task == 1 else 40, "course": row["course"], "guide_html": "", "outline": []}
    sample = clean(tree(q.get("explain")), media, used)
    if len(text(sample)) > 200:
        extra["outline"] = [{"name": "Bài mẫu", "html": sample}]
    env["content"] = {"schema_version": 2, "sections": [{"key": "task", "title": env["title"], "blocks": [{"type": "html", "html": prompt}], "groups": [
        {"key": "essay", "interaction": "essay", "question_type": "", "questions": [{"key": "essay", "number": 1, "prompt_html": "", "min_words": words}]}]}], "extra": extra}
    env["files"] = sorted(used)
    return env


def speaking(media, row, qs, env):
    """Mia keeps one speaking question per test. Questions Mia already has are dropped in main()."""
    out = []
    m = re.search(r"part\s*([123])", f"{row['title']} {row['passage']}", re.I)
    for i, q in enumerate(qs, 1):
        used = set()
        body = re.sub(r"Press the play button to listen to the question,? and then record your answer\.?", "", q.get("question") or "", flags=re.I)
        t = tree(body)
        plain = text(t)
        title = re.sub(r"\s+", " ", q.get("title") or "").strip()
        if len(plain.split()) < 4 and len(title.split()) >= 4:
            t, plain = tree(html.escape(title)), title
        if len(plain.split()) < 4 or re.match(r"nghe và nhắc lại|listen and repeat", plain, re.I):
            continue
        cue = bool(re.search(r"you should say", plain, re.I))
        part = 2 if cue else int(m.group(1)) if m else 1
        body = clean(t, media, used)
        prompt = re.split(r"you should say", plain, flags=re.I)[0].strip(" :") if cue else plain
        e = {**env, "source": f"{env['source']}-q{i}", "title": prompt[:120], "part": part, "task": str(part), "duration_sec": 180 if part == 2 else 60}
        item = {"key": "q1", "number": 1, "prompt_html": html.escape(prompt, quote=False), "cue_card_html": body if cue else "", "time_limit": 120 if part == 2 else 45, "think_sec": 60 if part == 2 else 5, "samples": []}
        sample = clean(tree(q.get("explain")), media, used)
        if len(text(sample)) > 40:
            item["samples"] = [{"title": "Sample", "html": sample}]
        e["content"] = {"schema_version": 2, "sections": [{"key": "speaking", "title": prompt[:120], "blocks": [], "groups": [{"key": "g1", "interaction": "speech", "question_type": "", "questions": [item]}]}], "extra": {"part": part, "topic": "", "course": row["course"]}}
        e["files"] = sorted(used)
        out.append(e)
    if not out:
        raise Bad("questions are only in a video")
    return out


def squash(s):
    return " ".join(re.findall(r"\w+", s.lower().replace("’", "").replace("'", "")))


SAYS = re.compile(r"(?:đáp án|answer)(?:\s+(?:đúng|là|is|the))*\s*[:=]?\s*(not given|true|false|yes|no|[A-K])(?![\w'’])", re.I)


def disputed(env):
    """(number, answer, what the explanation says) where the source's explanation names one answer and the key has another."""
    for sec in env["content"]["sections"]:
        for g in sec["groups"]:
            for q in g["questions"]:
                key = [str(a).upper() for a in q.get("answer") or []]
                if len(key) != 1 or not (key[0] in TF + YN or re.fullmatch("[A-K]", key[0])):
                    continue
                said = {m.group(1).upper() for m in SAYS.finditer(text(tree((q.get("explanation") or {}).get("vi") or "<p></p>"))) if len(m.group(1)) > 1 or m.group(1).isupper()}
                if len(said) == 1 and key[0] not in said and (len(key[0]) > 1) == (len(min(said)) > 1):
                    yield q["number"], key[0], min(said)


def _init(root):
    global ROOT, MEDIA
    ROOT, MEDIA = root, Media(root)


def _one(row):
    try:
        return convert(ROOT, MEDIA, row)
    except Bad as e:
        return str(e)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("root", type=Path)
    ap.add_argument("--wave", action="append", help="1 Cambridge 21, 2 Forecast, 3 vocabulary and grammar, 4 the rest")
    ap.add_argument("--ids", type=Path, help="only these part ids (one per line)")
    ap.add_argument("--out", type=Path)
    a = ap.parse_args()
    rows = [r for r in csv.DictReader((a.root / "index/import-list.csv").open(encoding="utf-8-sig")) if r["ready"] == "True" and (not a.wave or r["wave"] in a.wave)]
    if a.ids:
        want = set(a.ids.read_text(encoding="utf-8").split())
        rows = [r for r in rows if r["id"] in want]
    out = a.out or a.root / "export" / ("wave-" + "-".join(a.wave) if a.wave else "all")
    out.mkdir(parents=True, exist_ok=True)
    for f in out.glob("*.json"):
        f.unlink()
    have = {squash(x["question"]) for x in csv.DictReader((a.root / "index/speaking-questions.csv").open(encoding="utf-8-sig")) if x["in_mia"]}
    bad, ok, seen_q, check = [], collections.Counter(), set(), []
    with ProcessPoolExecutor(3, initializer=_init, initargs=(a.root,)) as ex:
        done = list(ex.map(_one, rows, chunksize=40))
    for r, res in zip(rows, done):
        try:
            if isinstance(res, str):
                raise Bad(res)
            for env in res:
                if env["skill"] == "speaking":
                    k = squash(text(env["content"]["sections"][0]["groups"][0]["questions"][0]["prompt_html"]))
                    full = squash(text(env["content"]["sections"][0]["groups"][0]["questions"][0]["cue_card_html"])) or k
                    if k in seen_q or full in have or k in have:
                        ok["speaking repeated"] += 1
                        continue
                    seen_q.add(k)
                err = validate_envelope(env)
                blob = json.dumps(env["content"], ensure_ascii=False)
                if BRAND.search(blob) or ADS.search(blob):
                    err.append("source brand or advert left in the content")
                if err:
                    raise Bad("; ".join(err[:3]))
                (out / (env["source"].replace(":", "-") + ".json")).write_text(json.dumps(env, ensure_ascii=False, indent=1), encoding="utf-8")
                ok[env["skill"]] += 1
                check += [{"source": env["source"], "title": env["title"], "question": n, "answer": a, "explanation_says": b} for n, a, b in disputed(env)]
        except Bad as e:
            bad.append({"id": r["id"], "wave": r["wave"], "skill": r["skill"], "types": r["types"], "title": r["title"], "why": str(e)})
    with (out / "_report.csv").open("w", encoding="utf-8-sig", newline="") as h:
        w = csv.DictWriter(h, ["id", "wave", "skill", "types", "title", "why"])
        w.writeheader()
        w.writerows(bad)
    with (out / "_check.csv").open("w", encoding="utf-8-sig", newline="") as h:
        w = csv.DictWriter(h, ["source", "title", "question", "answer", "explanation_says"])
        w.writeheader()
        w.writerows(check)
    print(f"{len(rows)} parts -> {sum(v for k, v in ok.items() if ' ' not in k)} tests {dict(ok)}; {len(bad)} parts refused -> {out / '_report.csv'}; {len(check)} answers to look at -> _check.csv")
    for why, n in collections.Counter(re.sub(r"^question \d+: ", "", re.sub(r"\d+|\[.*", "#", b["why"]))[:70] for b in bad).most_common(20):
        print(f"  {n:4} {why}")


if __name__ == "__main__":
    main()
