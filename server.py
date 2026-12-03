from __future__ import annotations

import json
import mimetypes
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote
from .organizer import organize, scan_folder

ROOT = Path(__file__).resolve().parent

class Handler(BaseHTTPRequestHandler):
    server_version = "ARA423/1.0"

    def do_GET(self):
        path = unquote(self.path.split("?", 1)[0])
        if path == "/":
            target = ROOT / "templates" / "index.html"
        elif path.startswith("/static/"):
            target = (ROOT / path.lstrip("/")).resolve()
            if ROOT not in target.parents:
                return self.send_error(404)
        else:
            return self.send_error(404)
        if not target.is_file():
            return self.send_error(404)
        data = target.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", mimetypes.guess_type(str(target))[0] or "application/octet-stream")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(data)

    def do_POST(self):
        try:
            length = int(self.headers.get("Content-Length", "0"))
            payload = json.loads(self.rfile.read(length) or b"{}")
            if self.path == "/api/scan":
                result = scan_folder(payload.get("folder", ""))
            elif self.path == "/api/organize":
                result = organize(payload.get("folder", ""), payload.get("selections", []))
            else:
                return self.send_error(404)
            self._json(200, result)
        except (ValueError, OSError, json.JSONDecodeError) as exc:
            self._json(400, {"error": str(exc)})

    def _json(self, status, payload):
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, fmt, *args):
        print(f"[{self.log_date_time_string()}] {fmt % args}")

def main():
    host = os.environ.get("ARA_HOST", "127.0.0.1")
    port = int(os.environ.get("ARA_PORT", "4230"))
    server = ThreadingHTTPServer((host, port), Handler)
    print(f"ARA 423 ativo em http://{host}:{port}")
    server.serve_forever()

if __name__ == "__main__":
    main()
