"""Small standard-library web server for the bug report normalizer."""
from __future__ import annotations

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from pro import InputError, normalize

ROOT = Path(__file__).resolve().parent


class Handler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        if self.path not in ("/", "/index.html"):
            self.send_error(404)
            return
        page = (ROOT / "index.html").read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(page)))
        self.end_headers()
        self.wfile.write(page)

    def do_POST(self) -> None:
        if self.path != "/normalize":
            self.send_error(404)
            return
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if size > 16_384:
                raise InputError("Request is too large.")
            payload = json.loads(self.rfile.read(size))
            if not isinstance(payload, dict):
                raise InputError("Request must be a JSON object.")
            result = normalize(payload.get("notes"))
            status = 200
        except (json.JSONDecodeError, UnicodeDecodeError):
            result, status = {"error": "Request body must be valid JSON."}, 400
        except (InputError, ValueError) as exc:
            result, status = {"error": str(exc)}, 400
        body = json.dumps(result, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt: str, *args: object) -> None:
        print("%s - %s" % (self.address_string(), fmt % args))


if __name__ == "__main__":
    address = ("127.0.0.1", 8000)
    print(f"Bug report normalizer available at http://{address[0]}:{address[1]}")
    ThreadingHTTPServer(address, Handler).serve_forever()
