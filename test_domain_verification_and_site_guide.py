"""Regressions for ownership proof, CSRF, image intent and Dashboard guidance."""
import os
import tempfile
from types import SimpleNamespace
from unittest.mock import patch

DB_PATH = os.path.join(tempfile.gettempdir(), "cyberlord-domain-verification.db")
os.environ["DATABASE_URL"] = "sqlite:///" + DB_PATH
os.environ["CYBERLORD_CSRF_ENABLED"] = "true"

import app as cyberlord
from site_features import answer_site_feature_question


def _txt(value):
    return [SimpleNamespace(strings=[value.encode("utf-8")])]


def test_csrf_blocks_monitoring_post_without_token():
    cyberlord.app.config.update(TESTING=True)
    with cyberlord.app.test_client() as client:
        with client.session_transaction() as session:
            session["_user_id"] = "1"
            session["_fresh"] = True
        response = client.post("/monitoring/1/verify")
    assert response.status_code == 403


def test_dns_verification_requires_an_exact_token():
    cyberlord.app.config.update(TESTING=True)
    with cyberlord.app.app_context():
        cyberlord.db.drop_all()
        cyberlord.db.create_all()
        user = cyberlord.User(email="owner@example.com", password_hash="x", plan="pro")
        cyberlord.db.session.add(user)
        cyberlord.db.session.commit()
        user_id = user.id
        item = cyberlord.MonitoredDomain(user_id=user_id, domain="example.com", verification_token="cyberlord-verify=exact-token")
        cyberlord.db.session.add(item)
        cyberlord.db.session.commit()
        item_id = item.id
    with cyberlord.app.test_client() as client:
        with client.session_transaction() as session:
            session["_user_id"] = str(user_id)
            session["_fresh"] = True
            session["_csrf_token"] = "csrf"
        with patch.object(cyberlord.dns.resolver, "resolve", return_value=_txt("prefix-cyberlord-verify=exact-token")):
            response = client.post("/monitoring/%d/verify" % item_id, data={"_csrf_token": "csrf"})
        assert response.status_code == 302
        with cyberlord.app.app_context():
            assert cyberlord.db.session.get(cyberlord.MonitoredDomain, item_id).verified is False
        with patch.object(cyberlord.dns.resolver, "resolve", return_value=_txt("cyberlord-verify=exact-token")):
            response = client.post("/monitoring/%d/verify" % item_id, data={"_csrf_token": "csrf"})
        assert response.status_code == 302
        with cyberlord.app.app_context():
            assert cyberlord.db.session.get(cyberlord.MonitoredDomain, item_id).verified is True


def test_visual_discussion_and_analysis_never_create_images():
    assert not cyberlord._image_generation_intent("Explain phishing with a diagram")
    assert not cyberlord._image_generation_intent("Analyse this attached image for phishing clues")
    assert not cyberlord._is_cybersecurity_visual_request("Explain a phishing diagram")
    assert cyberlord._is_cybersecurity_visual_request("Create an image explaining phishing")


def test_dashboard_guide_is_grounded_in_known_features():
    monitoring = answer_site_feature_question("How does domain monitoring work?")
    assert "_cyberlord-verification.<domain>" in monitoring
    assert "never changes DNS" in monitoring
    overview = answer_site_feature_question("Explain every website feature and navigation area")
    assert "Dashboard AI" in overview and "Paystack" in overview and "Super Mode" in overview
