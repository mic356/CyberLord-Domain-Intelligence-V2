#!/usr/bin/env python3
"""Focused regressions for recent security and worker changes."""
import os
import tempfile

DB_PATH = os.path.join(tempfile.gettempdir(), "cyberlord-security-changes.db")
os.environ["DATABASE_URL"] = "sqlite:///" + DB_PATH
os.environ["CYBERLORD_CSRF_ENABLED"] = "true"

if os.path.exists(DB_PATH):
    os.remove(DB_PATH)

import app as appmod


def run():
    appmod.app.config.update(TESTING=True)
    client = appmod.app.test_client()

    login_page = client.get("/login")
    assert login_page.status_code == 200
    html = login_page.get_data(as_text=True)
    assert 'name="_csrf_token"' in html

    denied = client.post("/logout")
    assert denied.status_code == 403

    source = open(os.path.join(os.path.dirname(__file__), "app.py"), encoding="utf-8").read()
    assert "CHANGE-ME-TO-A-LONG-RANDOM-SECRET" not in source
    assert "def run_sandboxed_code" not in source
    assert 'def code_lab_run():\n    return jsonify' in source

    code_lab_template = open(
        os.path.join(os.path.dirname(__file__), "templates", "code_lab.html"),
        encoding="utf-8",
    ).read()
    assert "loadPyodide" in code_lab_template
    assert "/api/code-lab/run" not in code_lab_template

    print("PASS: CSRF fields, browser-only Code Lab, and secret fallback removal")


if __name__ == "__main__":
    run()
