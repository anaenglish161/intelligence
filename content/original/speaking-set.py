"""Generates the original Mia Speaking items (one envelope per file) next to this script.
Run: python speaking-set.py   (then ingest the JSON files with workflows/content-ingest/scripts/ingest.py)
"""
import json
from pathlib import Path

ITEMS = [
    ("speaking-p1-hometown", "Speaking Part 1 – Your hometown", 1, [
        ("Where is your hometown?", 30, "", [("Quê tôi ở Huế", "<p>I come from Hue, a historic city in the centre of Vietnam. It used to be the capital, so it's famous for its old citadel and royal tombs.</p>", [("historic", "có tính lịch sử"), ("citadel", "kinh thành, thành luỹ")])]),
        ("What do you like most about it?", 30, "", [("Nhịp sống chậm", "<p>What I like most is the slow pace of life. People aren't in a rush, and in the evening you can sit by the Perfume River and just relax.</p>", [("pace of life", "nhịp sống"), ("in a rush", "vội vã")])]),
        ("Has your hometown changed much in recent years?", 30, "", []),
        ("Would you like to live there in the future?", 30, "", []),
    ]),
    ("speaking-p1-free-time", "Speaking Part 1 – Free time", 1, [
        ("What do you usually do in your free time?", 30, "", [("Đọc sách và chạy bộ", "<p>I usually read or go jogging in the park near my house. Jogging helps me clear my head after a long day at school.</p>", [("clear my head", "làm đầu óc thư thái")])]),
        ("Do you prefer spending free time alone or with friends?", 30, "", []),
        ("Did you have the same hobbies when you were a child?", 30, "", []),
        ("Is there a new hobby you would like to try?", 30, "", []),
    ]),
    ("speaking-p2-teacher", "Speaking Part 2 – A teacher who influenced you", 2, [
        ("Describe a teacher who has influenced you.", 120,
         "<p>You should say:</p><ul><li>who this teacher was</li><li>what subject he or she taught</li><li>what was special about this teacher</li></ul><p>and explain how this teacher influenced you.</p><p><i>You will have 1 minute to prepare and should speak for 1–2 minutes.</i></p>",
         [("Cô giáo dạy Văn cấp 3", "<p>I'd like to talk about Ms Lan, who taught me literature in high school. At first I wasn't keen on the subject at all, because I thought it was just about memorising long essays. But Ms Lan completely changed my mind. Instead of asking us to learn model answers by heart, she encouraged us to express our own opinions, even when they were different from hers. She often brought newspaper articles and short films into class and asked us to connect them with the books we were reading.</p><p>What made her special was her patience. When I wrote a weak essay, she didn't just give me a low mark; she sat down with me and showed me exactly how to organise my ideas. Thanks to her, I became much more confident in writing, and I think that's the main reason I enjoy writing essays in English today.</p>",
           [("wasn't keen on", "không thích lắm"), ("learn by heart", "học thuộc lòng"), ("changed my mind", "thay đổi suy nghĩ của tôi")])]),
    ]),
    ("speaking-p2-place-water", "Speaking Part 2 – A place near water", 2, [
        ("Describe a place near water (a river, lake or the sea) that you enjoyed visiting.", 120,
         "<p>You should say:</p><ul><li>where it is</li><li>when you went there</li><li>what you did there</li></ul><p>and explain why you enjoyed it.</p><p><i>You will have 1 minute to prepare and should speak for 1–2 minutes.</i></p>",
         [("Biển Quy Nhơn", "<p>The place I'd like to describe is Ky Co beach in Quy Nhon, on the south-central coast of Vietnam. I went there with my family last summer. The water was incredibly clear, almost turquoise, and the beach was surrounded by cliffs, so it felt quite secluded. We spent the morning swimming and snorkelling, and in the afternoon we climbed a small hill to watch the sunset. What I enjoyed most was that it wasn't overcrowded like some famous beaches, so we could really relax.</p>",
           [("turquoise", "xanh ngọc"), ("secluded", "yên tĩnh, tách biệt"), ("overcrowded", "quá đông đúc")])]),
    ]),
    ("speaking-p3-education", "Speaking Part 3 – Education and teachers", 3, [
        ("What qualities make a good teacher?", 60, "", [("Kiên nhẫn và truyền cảm hứng", "<p>I'd say patience is the most important quality, because students learn at different speeds. A good teacher also needs to inspire curiosity rather than simply deliver information, since students now can find facts online anyway.</p>", [("inspire curiosity", "khơi gợi sự tò mò")])]),
        ("Will online learning replace teachers in the future?", 60, "", []),
        ("Should schools focus more on practical skills than on academic subjects?", 60, "", []),
    ]),
    ("speaking-p3-environment", "Speaking Part 3 – Environment and lifestyle", 3, [
        ("Why do many people find it hard to live in an environmentally friendly way?", 60, "", []),
        ("Who should be responsible for protecting the environment: governments or individuals?", 60, "", [("Cả hai, nhưng chính phủ dẫn dắt", "<p>I think it's a shared responsibility, but governments have to take the lead. Individuals can recycle or use less plastic, but only governments can pass laws that make big polluters change their behaviour.</p>", [("take the lead", "dẫn đầu"), ("polluters", "bên gây ô nhiễm")])]),
        ("How might people's lifestyles change in the next twenty years because of climate change?", 60, "", []),
    ]),
]

here = Path(__file__).parent
for slug, title, part, questions in ITEMS:
    qs = []
    for i, (prompt, limit, cue, samples) in enumerate(questions, 1):
        qs.append({"key": f"q{i}", "number": i, "prompt_html": prompt, "cue_card_html": cue, "time_limit": limit,
                   "samples": [{"idea": idea, "content": html, "vocab": [{"value": v, "meaning": m} for v, m in vocab]} for idea, html, vocab in samples]})
    env = {"source": f"mia:{slug}", "title": title, "skill": "speaking", "program": "academic", "kind": "practice",
           "duration_sec": 300 if part == 2 else 600, "task": str(part),
           "content": {"schema_version": 2, "sections": [{"key": "speaking", "title": title, "blocks": [],
                                                           "groups": [{"key": "g1", "interaction": "speech", "question_type": "", "questions": qs}]}],
                       "extra": {"part": part}}}
    (here / f"{slug}.json").write_text(json.dumps(env, ensure_ascii=False, indent=1), "utf-8")
    print("wrote", slug)
