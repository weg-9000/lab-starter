import json

from app import app


def call(path):
    captured = {}

    def start_response(status, headers):
        captured["status"] = status
        captured["headers"] = dict(headers)

    body = b"".join(app({"PATH_INFO": path, "REQUEST_METHOD": "GET"}, start_response))
    return captured["status"], json.loads(body.decode("utf-8"))


def test_health_returns_200_ok():
    status, body = call("/health")
    assert status.startswith("200")
    assert body == {"status": "ok"}


def test_unknown_path_returns_404():
    status, _ = call("/nope")
    assert status.startswith("404")
