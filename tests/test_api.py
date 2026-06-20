import requests

BASE = "http://localhost:8080"


def test_health():
    r = requests.get(f"{BASE}/health")
    assert r.status_code == 200
    assert r.json().get("status") == "ok"


def test_predict():
    r = requests.post(f"{BASE}/predict", json={"inputs": "hello world"})
    assert r.status_code == 200
    j = r.json()
    assert "result" in j
    assert j["result"]["tokens"] == 2
