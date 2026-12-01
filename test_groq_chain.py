#!/usr/bin/env python3
"""Groq chain test. Run: python3 test_groq_chain.py
Checks: py_compile already done; / 200, /faq 200, /tutor 302 (anon);
no keys -> built-in KB answers; fake GROQ_API_KEY -> hits Groq endpoint,
fails silently, answer still returned (no crash).
"""
import os, sys, json
os.environ["DATABASE_URL"] = "sqlite:///" + os.path.abspath("test_groq.db")
for p in ("test_groq.db",):
    if os.path.exists(p):
        os.remove(p)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
paths = []
fails = []
def check(name, cond, extra=""):
    s = "pass" if cond else "FAIL"
    print(f"[{s}] {name}" + (f" ({extra})" if extra else ""))
    if not cond:
        fails.append(name)

# ensure no keys leak into the no-key test
os.environ.pop("GEMINI_API_KEY", None)
os.environ.pop("GROQ_API_KEY", None)
import app as appmod
from unittest import mock

c = appmod.app.test_client()
r = c.get("/")
check("GET / -> 200", r.status_code == 200, str(r.status_code))
r = c.get("/faq")
check("GET /faq -> 200", r.status_code == 200, str(r.status_code))
r = c.get("/tutor")
check("anon /tutor -> 302", r.status_code == 302, str(r.status_code))

# logged-in user for /api/ai-assistant
from datetime import datetime, timedelta, timezone
with appmod.app.app_context():
    u = appmod.User(email="groqtest@test.local")
    u.set_password("testpass123")
    u.plan = "free"
    appmod.db.session.add(u)
    appmod.db.session.commit()
appmod._rate_store.clear()
c.post("/login", data={"email": "groqtest@test.local", "password": "testpass123"}, follow_redirects=False)
with appmod.app.app_context():
    history_user = appmod.User.query.filter_by(email="groqtest@test.local").first()
    history_rows = [
        ("domain_scan", "alpha.example", {"found": False}),
        ("dns_lookup", "beta.example", {"status": "source_unavailable"}),
        ("domain_scan", "gamma.example", {"findings": [{"title": "Review DNS"}]}),
        ("email_lookup", "delta.example", {"found": False}),
        ("dns_lookup", "epsilon.example", {"status": "ok"}),
        ("domain_scan", "zeta.example", {"found": True}),
    ]
    for tool, target, result in history_rows:
        appmod.db.session.add(appmod.ScanHistory(
            user_id=history_user.id, tool=tool, target=target,
            result_json=json.dumps(result),
            created_at=datetime.now(timezone.utc).replace(tzinfo=None)))
    appmod.db.session.commit()
history_page = c.get("/dashboard")
history_html = history_page.get_data(as_text=True)
check("dashboard renders searchable, status-filtered scan history",
      history_page.status_code == 200 and 'id="history-search"' in history_html
      and 'id="history-tool-filter"' in history_html and 'id="history-status-filter"' in history_html
      and "Exposure reported" in history_html and "Source unavailable" in history_html)

def ask():
    appmod._rate_store.clear()
    # main persona, general question (phishing in main is tutor-redirect)
    return c.post("/api/ai-assistant", json={"persona": "main", "messages": [{"role": "user", "content": "tell me about toyota corolla"}]})

check("portable Lagos datetime formatting", "(Lagos time)" in appmod._current_datetime_line())

# 1) no keys -> built-in KB answers
os.environ.pop("GEMINI_API_KEY", None)
os.environ.pop("GROQ_API_KEY", None)
r = ask()
body = r.get_json() or {}
check("no keys: /api/ai-assistant 200", r.status_code == 200, str(r.status_code))
check("no keys: reply returned", bool(body.get("reply")), str(body)[:120])
check("no keys: mode is built-in-fallback", body.get("mode") == "built-in-fallback", str(body))
with appmod.app.app_context():
    remembered = appmod._memory_store().load(str(appmod.User.query.filter_by(email="groqtest@test.local").first().id))
check("successful chat stores a short account topic", any(row.get("kind") == "topic" and "toyota corolla" in row.get("summary", "").lower() for row in remembered))

# 2) fake GROQ_API_KEY -> request goes to Groq endpoint, failure falls back silently
os.environ["GROQ_API_KEY"] = "fake-key-123"
os.environ.pop("GEMINI_API_KEY", None)
seen = {}
real_post = appmod.requests.post
def fake_post(url, **kw):
    seen.setdefault("calls", []).append(url)
    if "api.groq.com" in url:
        seen["groq_headers"] = kw.get("headers", {})
        seen["groq_json"] = kw.get("json", {})
        seen["groq_timeout"] = kw.get("timeout")
        raise appmod.requests.exceptions.ConnectionError("fake groq unreachable")
    return real_post(url, **kw)
with mock.patch.object(appmod.requests, "post", fake_post):
    r = ask()
body = r.get_json() or {}
groq_calls = [u for u in seen.get("calls", []) if "api.groq.com/openai/v1/chat/completions" in u]
check("fake GROQ: request hit Groq endpoint", len(groq_calls) >= 1, str(seen.get("calls")))
check("fake GROQ: OpenAI-compatible body with model+messages",
      seen.get("groq_json", {}).get("model") in ("llama-3.3-70b-versatile", "openai/gpt-oss-20b") and bool(seen.get("groq_json", {}).get("messages")),
      str(seen.get("groq_json", {}))[:200])
check("fake GROQ: Authorization bearer header",
      seen.get("groq_headers", {}).get("Authorization") == "Bearer fake-key-123", str(seen.get("groq_headers")))
check("fake GROQ: short timeout set", seen.get("groq_timeout") == 12, str(seen.get("groq_timeout")))
check("fake GROQ: no crash, 200 returned", r.status_code == 200, str(r.status_code))
check("fake GROQ: answer still returned via fallback", bool(body.get("reply")) and body.get("mode") == "built-in-fallback", str(body)[:120])

# 3) fake GROQ_API_KEY + mocked success -> groq reply used
class FakeResp:
    status_code = 200
    def raise_for_status(self): pass
    def json(self):
        return {"choices": [{"message": {"content": "Groq says: phishing tricks people."}}]}
def fake_post_ok(url, **kw):
    seen.setdefault("calls2", []).append(url)
    if "api.groq.com" in url:
        return FakeResp()
    return real_post(url, **kw)
with mock.patch.object(appmod.requests, "post", fake_post_ok):
    r = ask()
body = r.get_json() or {}
check("groq success: mode=groq", body.get("mode") == "groq" and body.get("model") in ("llama-3.3-70b-versatile", "openai/gpt-oss-20b"), str(body)[:160])

# 4) Gemini is the primary provider and returns a model identified in the response.
class FakeGeminiResp:
    status_code = 200
    def raise_for_status(self): pass
    def json(self):
        return {"candidates": [{"content": {"parts": [{"text": "Gemini says: use strong account security."}]}}]}

os.environ["GEMINI_API_KEY"] = "fake-gemini-key"
os.environ.pop("GROQ_API_KEY", None)
seen_gemini = {}
def fake_gemini_ok(url, **kw):
    seen_gemini["url"] = url
    seen_gemini["headers"] = kw.get("headers", {})
    return FakeGeminiResp()
with mock.patch.object(appmod.requests, "post", fake_gemini_ok):
    r = ask()
body = r.get_json() or {}
check("Gemini success: mode=gemini", body.get("mode") == "gemini", str(body)[:160])
check("Gemini request uses the configured key and default model",
      seen_gemini.get("headers", {}).get("x-goog-api-key") == "fake-gemini-key"
      and "/models/gemini-3.8-flash:generateContent" in seen_gemini.get("url", ""),
      str(seen_gemini))

# 4a) Public-link requests use Gemini grounding and expose only safe HTTPS sources.
class FakeGroundedGeminiResp(FakeGeminiResp):
    def json(self):
        return {"candidates": [{
            "content": {"parts": [{"text": "The page covers account security."}]},
            "groundingMetadata": {"groundingChunks": [
                {"web": {"uri": "https://docs.example.org/security", "title": "Security guide"}},
                {"web": {"uri": "http://insecure.example.org"}},
                {"web": {"uri": "https://user:secret@example.org/private"}},
            ]},
        }]}
seen_grounded = {}
def fake_grounded_post(url, **kw):
    seen_grounded["url"] = url
    seen_grounded["payload"] = kw.get("json", {})
    return FakeGroundedGeminiResp()
with mock.patch.object(appmod.requests, "post", fake_grounded_post):
    r = c.post("/api/ai-assistant", json={"persona": "main", "messages": [
        {"role": "user", "content": "Summarize https://docs.example.org/article"}
    ]})
grounded_body = r.get_json() or {}
check("link request enables Google Search grounding",
      bool(seen_grounded.get("payload", {}).get("tools", [{}])[0].get("google_search") is not None))
check("grounded link request returns verified HTTPS sources",
      grounded_body.get("source_links") == [{"title": "Security guide", "url": "https://docs.example.org/security"}],
      str(grounded_body.get("source_links")))

# Without Gemini grounding, link requests must not be answered from guesswork.
with mock.patch.dict(os.environ, {"GEMINI_API_KEY": "", "GROQ_API_KEY": ""}):
    r = c.post("/api/ai-assistant", json={"persona": "main", "messages": [
        {"role": "user", "content": "Please review https://docs.example.org/article"}
    ]})
link_unavailable = r.get_json() or {}
check("link lookup without Gemini is transparent",
      link_unavailable.get("mode") == "web-lookup-unavailable" and "couldn't verify" in link_unavailable.get("reply", "").lower(),
      str(link_unavailable))

# Tutor prompts receive bounded, query-relevant curated knowledge.
seen_tutor = {}
def fake_tutor_post(url, **kw):
    seen_tutor["payload"] = kw.get("json", {})
    return FakeGeminiResp()
tutor_lesson = appmod.ACADEMY_LESSONS[0]
with mock.patch.object(appmod.requests, "post", fake_tutor_post):
    r = c.post("/api/ai-assistant", json={
        "persona": "tutor",
        "lesson_slug": tutor_lesson["slug"],
        "messages": [{"role": "user", "content": "Explain phishing and email defense"}],
    })
tutor_prompt_parts = (((seen_tutor.get("payload") or {}).get("systemInstruction") or {}).get("parts") or [])
tutor_prompt = "\n".join(part.get("text", "") for part in tutor_prompt_parts if isinstance(part, dict))
check("Tutor prompt includes relevant curated knowledge",
      r.status_code == 200 and "Relevant curated CyberLord knowledge-base entries" in tutor_prompt and "phishing" in tutor_prompt.lower())

# 5) A Gemini provider failure moves to the configured Groq backup.
os.environ["GROQ_API_KEY"] = "fake-groq-key"
seen_chain = []
def fake_gemini_to_groq(url, **kw):
    seen_chain.append(url)
    if "generativelanguage.googleapis.com" in url:
        raise appmod.requests.exceptions.ConnectionError("fake Gemini unavailable")
    if "api.groq.com" in url:
        return FakeResp()
    raise AssertionError("Unexpected AI provider URL")
with mock.patch.object(appmod.requests, "post", fake_gemini_to_groq):
    r = ask()
body = r.get_json() or {}
check("Gemini failure: Groq fallback returns an answer",
      body.get("mode") == "groq" and bool(body.get("reply")), str(body)[:160])
check("Gemini failure: provider order is Gemini then Groq",
      len(seen_chain) == 4
      and all("generativelanguage.googleapis.com" in url for url in seen_chain[:3])
      and "api.groq.com" in seen_chain[3], str(seen_chain))

print("FAILURES:", fails or "none")
sys.exit(1 if fails else 0)
