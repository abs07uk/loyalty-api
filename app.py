"""Loyalty API: a tiny service for the HRG platform lab."""
import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

VERSION = os.environ.get("APP_VERSION", "dev")
PORT = int(os.environ.get("PORT", "8080"))


def points_for(spend_pence: int) -> int:
    """1 loyalty point per whole pound spent."""
    return max(spend_pence, 0) // 100


class Handler(BaseHTTPRequestHandler):
    def _send(self, status: int, body: dict) -> None:
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/healthz":
            self._send(200, {"status": "ok"})
        elif self.path == "/":
            self._send(200, {"service": "loyalty-api", "version": VERSION})
        elif self.path.startswith("/points/"):
            try:
                spend = int(self.path.split("/")[2])
            except ValueError:
                self._send(400, {"error": "spend must be a whole number of pence"})
                return
            self._send(200, {"spend_pence": spend, "points": points_for(spend)})
        else:
            self._send(404, {"error": "not found"})

    def log_message(self, fmt, *args):  # one line per request to stdout
        print(f"{self.address_string()} {fmt % args}", flush=True)


if __name__ == "__main__":
    print(f"loyalty-api {VERSION} listening on :{PORT}", flush=True)
    HTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
