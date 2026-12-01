#!/usr/bin/env python3
"""Academy course platform tests. Run: python3 test_academy.py"""
import os, re, sys
from unittest import mock
os.environ["DATABASE_URL"] = "sqlite:///" + os.path.abspath("test_academy.db")
if os.path.exists("test_academy.db"):
    os.remove("test_academy.db")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import app as appmod
from datetime import datetime, timedelta

failures = []
def check(name, cond, extra=""):
    status = "pass" if cond else "FAIL"
    print(f"[{status}] {name}" + (f" ({extra})" if extra else ""))
    if not cond:
        failures.append(name)

c = appmod.app.test_client()
for path in ("/", "/faq", "/privacy"):
    r = c.get(path)
    check(f"GET {path} -> 200", r.status_code == 200, str(r.status_code))
r = c.get("/academy")
check("anon /academy redirects to login", r.status_code in (301, 302), str(r.status_code))

def make_user(email, plan):
    with appmod.app.app_context():
        u = appmod.User(email=email)
        u.set_password("testpass123")
        u.plan = plan
        u.plan_expires_at = datetime.utcnow() + timedelta(days=30) if plan != "free" else None
        appmod.db.session.add(u)
        appmod.db.session.commit()
        uid = u.id
    return uid

def login(email):
    appmod._rate_store.clear()
    return c.post("/login", data={"email": email, "password": "testpass123"}, follow_redirects=False)

def logout():
    c.get("/logout", follow_redirects=False)

free = make_user("free@test.local", "free")
pro = make_user("pro@test.local", "pro")
plus = make_user("plus@test.local", "pro_plus")

# free user
login("free@test.local")
r = c.get("/dashboard")
dashboard_body = r.get_data(as_text=True)
with c.session_transaction() as browser_session:
    csrf_token = browser_session.get("_csrf_token", "")
api_headers = {"X-CSRF-Token": csrf_token}
tool_cards = re.findall(r'<article class="tool-card[^"]*"[^>]*>', dashboard_body)
visible_tool_cards = [tag for tag in tool_cards if " hidden" not in tag]
check("dashboard shows four tools before expansion", r.status_code == 200 and len(visible_tool_cards) == 4)
tool_images = re.findall(r'<img class="tool-photo" src="([^"]+)" alt="([^"]+)"', dashboard_body)
check("every security tool has a descriptive human photo",
      len(tool_images) == len(appmod.TOOL_NAMES)
      and set(appmod.TOOL_PHOTOS) == set(appmod.TOOL_NAMES)
      and all(description and os.path.isfile(
          os.path.join(appmod.app.static_folder, "security-tools", os.path.basename(src))
      ) for src, description in tool_images))
photo_responses = [c.get(src.split("?", 1)[0]) for src, _description in tool_images]
check("all dashboard photos are served as JPEG assets",
      len(photo_responses) == len(appmod.TOOL_NAMES)
      and all(response.status_code == 200 and response.mimetype == "image/jpeg"
              for response in photo_responses))
check("Gemini defaults to the configured documented model",
      appmod._gemini_model() == "gemini-3.8-flash")
check("tool cards no longer repeat long usage guides", "How to use this tool" not in dashboard_body)
r = c.get("/interaction-board")
board_body = r.get_data(as_text=True)
check("board uses a collapsible composer and discussion feed",
      r.status_code == 200 and 'class="community-compose panel"' in board_body
      and 'id="board-post-list"' in board_body)
r = c.get("/academy")
check("free /academy 200", r.status_code == 200, str(r.status_code))
body = r.get_data(as_text=True)
quiz_banks_valid = len(appmod.ACADEMY_LESSONS) == 35 and all(
    len(lesson.get("questions") or []) == 10
    and all(
        isinstance(q.get("question"), str) and q["question"].strip()
        and len(q.get("choices") or []) >= 3
        and isinstance(q.get("answer"), int) and q["answer"] in range(len(q["choices"]))
        and isinstance(q.get("explain"), str) and q["explain"].strip()
        for q in lesson["questions"]
    )
    and len({q["question"].strip().casefold() for q in lesson["questions"]}) == 10
    for lesson in appmod.ACADEMY_LESSONS
)
check("all lessons have ten distinct, answerable, explained questions", quiz_banks_valid)
with mock.patch.dict(os.environ, {"GEMINI_API_KEY": "", "GROQ_API_KEY": ""}):
    generated_quiz = c.post(
        "/api/academy/quiz/generate",
        json={"lesson_slug": "what-is-cybersecurity"},
        headers=api_headers,
    )
generated_body = generated_quiz.get_json() or {}
check("generated quiz uses ten questions from the requested lesson bank",
      generated_quiz.status_code == 200 and generated_body.get("provider") == "practice-bank"
      and len(generated_body.get("questions") or []) == 10
      and all(set(q) == {"question", "choices"} for q in generated_body.get("questions", [])))
incomplete_generated_quiz = c.post(
    "/api/academy/quiz/submit",
    json={"quiz_id": generated_body.get("quiz_id"), "answers": []},
    headers=api_headers,
)
check("generated quiz API rejects incomplete submissions", incomplete_generated_quiz.status_code == 400)
check("academy shows all 6 course titles", all(t in body for t in [
    "Cybersecurity Foundations", "Web Application Security", "Network Security",
    "Email", "Digital Forensics", "Career Path"]))
check("free course shows Start/Review", "Start lesson" in body)
check("locked course shows upgrade card + plan", "PRO PLUS" in body and "/dashboard#plans" in body)
check("lesson diagrams referenced", "academy/nmap-fundamentals.svg" in body)
check("human course cover referenced", "academy/course-foundations.jpg" in body)
check("course progress bar shown", "Course progress" in body and 'role="progressbar"' in body)
# lesson gating
r = c.get("/academy/nmap-fundamentals")
check("free user course1 lesson 200", r.status_code == 200, str(r.status_code))
lesson_body = r.get_data(as_text=True)
check("lesson has image", "academy/nmap-fundamentals.svg" in lesson_body)
check("lesson has objectives", "Learning outcomes" in lesson_body)
check("lesson has tutor panel", "Lesson tutor" in lesson_body)
check("quiz board includes question navigation and accessible answer groups",
      'class="quiz-question-map"' in lesson_body
      and 'class="quiz-answer-group"' in lesson_body
      and not re.search(r'<input[^>]*type="radio"[^>]*required', lesson_body))
radio_groups = re.findall(
    r'<div class="quiz-question" data-quiz-question="(\d+)"[^>]*>(.*?)</div>',
    lesson_body,
    re.S,
)
radio_groups_valid = len(radio_groups) == len(appmod.ACADEMY_LESSONS[
    next(i for i, lesson in enumerate(appmod.ACADEMY_LESSONS) if lesson["slug"] == "nmap-fundamentals")
]["questions"])
for question_index, markup in radio_groups:
    radios = re.findall(r'<input type="radio" name="([^"]+)" value="([^"]+)"', markup)
    radio_groups_valid = radio_groups_valid and bool(radios) and all(
        name == "answer_" + question_index for name, _ in radios
    ) and [int(value) for _, value in radios] == list(range(len(radios)))
check("quiz choices use one radio group per question", radio_groups_valid)
check("lesson knowledge check contains ten questions",
      lesson_body.count("class=\"quiz-question\" data-quiz-question=") == 10)
with mock.patch.object(appmod, "_generate_image_result",
                       return_value=([{"mime_type": "image/png", "data": "aW1hZ2U="}], "provider")):
    general_image = c.post("/api/ai-image", json={"prompt": "Create an image of a red fox"},
                           headers=api_headers)
check("general image generation remains available in Dashboard AI",
      general_image.status_code == 200 and len((general_image.get_json() or {}).get("images") or []) == 1)
blocked_cyber_image = c.post("/api/ai-image",
                             json={"prompt": "Create a phishing awareness diagram"},
                             headers=api_headers)
check("general image endpoint rejects cybersecurity visuals", blocked_cyber_image.status_code == 403)
tutor_image = c.post("/api/tutor-image",
                     json={"prompt": "Create a phishing awareness diagram"},
                     headers=api_headers)
tutor_image_body = tutor_image.get_json() or {}
check("Tutor image endpoint creates cybersecurity visuals offline",
      tutor_image.status_code == 200
      and bool((tutor_image_body.get("images") or [{}])[0].get("data"))
      and "Created offline" in tutor_image_body.get("text", ""))
main_cyber_visual = c.post(
    "/api/ai-assistant",
    json={"persona": "main", "messages": [{"role": "user", "content": "Create a phishing awareness diagram"}]},
    headers=api_headers,
)
check("main assistant routes cybersecurity visuals to Tutor",
      main_cyber_visual.status_code == 200
      and (main_cyber_visual.get_json() or {}).get("mode") == "tutor-redirect")
tutor_cyber_visual = c.post(
    "/api/ai-assistant",
    json={"persona": "tutor", "messages": [{"role": "user", "content": "Create a phishing awareness diagram"}]},
    headers=api_headers,
)
tutor_cyber_body = tutor_cyber_visual.get_json() or {}
check("Tutor chat creates cybersecurity visuals offline",
      tutor_cyber_visual.status_code == 200
      and tutor_cyber_body.get("image_generation") == "offline"
      and isinstance(tutor_cyber_body.get("tutor_remaining"), int)
      and bool((tutor_cyber_body.get("generated_images") or [{}])[0].get("data")))
r = c.get("/academy/xss-explained")
check("free user PRO lesson blocked 403", r.status_code == 403, str(r.status_code))
check("locked page offers upgrade", "View PRO plans" in r.get_data(as_text=True))
r = c.get("/academy/spf-dkim-dmarc-deep")
check("free user PRO PLUS lesson blocked 403", r.status_code == 403, str(r.status_code))
logout()

# pro user
login("pro@test.local")
r = c.get("/academy/xss-explained")
check("PRO user webapp lesson 200", r.status_code == 200, str(r.status_code))
r = c.get("/academy/tcp-handshake")
check("PRO user network lesson 200", r.status_code == 200, str(r.status_code))
r = c.get("/academy/spf-dkim-dmarc-deep")
check("PRO user PRO PLUS lesson blocked 403", r.status_code == 403, str(r.status_code))
logout()

# pro plus user
login("plus@test.local")
r = c.get("/academy/spf-dkim-dmarc-deep")
check("PRO PLUS email lesson 200", r.status_code == 200, str(r.status_code))
r = c.get("/academy/secplus-roadmap")
check("PRO PLUS career lesson 200", r.status_code == 200, str(r.status_code))
# submit a quiz end-to-end for progress
lesson = next(l for l in appmod.ACADEMY_LESSONS if l["slug"] == "what-is-cybersecurity")
data = {"answer_%d" % i: str(q["answer"]) for i, q in enumerate(lesson["questions"])}
incomplete = c.post("/academy/what-is-cybersecurity",
                    data={"answer_0": str(lesson["questions"][0]["answer"])},
                    follow_redirects=False)
check("static lesson quiz refuses incomplete submissions",
      incomplete.status_code == 302 and incomplete.headers.get("Location", "").endswith("#quiz-card"))
r = c.post("/academy/what-is-cybersecurity", data=data)
check("quiz submit 200", r.status_code == 200, str(r.status_code))
with appmod.app.app_context():
    row = appmod.AcademyProgress.query.filter_by(user_id=plus, lesson_slug="what-is-cybersecurity").first()
check("progress row saved + completed", row is not None and bool(row.completed_at) and row.best_score == 100,
      f"score={row.best_score if row else None}")
r = c.get("/academy")
check("course progress counts 1/10", "1 / 10 lessons complete" in r.get_data(as_text=True) or "1/10" in r.get_data(as_text=True).replace(" ", ""))
logout()

print("\n%d failures" % len(failures))
sys.exit(1 if failures else 0)
