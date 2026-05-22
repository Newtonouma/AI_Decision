import os

os.environ["APP_SKIP_LOAD_ASSETS"] = "1"

from app.api import app


def test_health():
    client = app.test_client()
    resp = client.get("/api/health")
    assert resp.status_code == 200
    payload = resp.get_json()
    assert payload["status"] == "ok"
