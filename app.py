"""Harbor Portal 최소 웹 앱.

표준 라이브러리만으로 동작하는 WSGI 앱입니다.
- GET /health -> 200, {"status": "ok"}
- GET /       -> 200, 간단한 안내 JSON
- 그 외 경로   -> 404

로컬 실행: python app.py  (PORT 환경변수, 기본 8000)
Azure App Service 시작 명령: python app.py
"""

import json
import os


def app(environ, start_response):
    path = environ.get("PATH_INFO", "/")
    if path == "/health":
        status = "200 OK"
        body = {"status": "ok"}
    elif path == "/":
        status = "200 OK"
        body = {"service": "harbor-portal", "health": "/health"}
    else:
        status = "404 Not Found"
        body = {"error": "not found", "path": path}
    payload = json.dumps(body).encode("utf-8")
    start_response(
        status,
        [
            ("Content-Type", "application/json; charset=utf-8"),
            ("Content-Length", str(len(payload))),
        ],
    )
    return [payload]


if __name__ == "__main__":
    from wsgiref.simple_server import make_server

    port = int(os.environ.get("PORT", "8000"))
    with make_server("0.0.0.0", port, app) as server:
        print(f"harbor-portal listening on port {port}")
        server.serve_forever()
