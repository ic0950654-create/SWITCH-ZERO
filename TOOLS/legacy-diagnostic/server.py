#!/usr/bin/env python3
"""Loopback-only HTTP diagnostic harness; it does not communicate with a Switch."""
from __future__ import annotations

import argparse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from urllib.parse import urlsplit


class DiagnosticHandler(BaseHTTPRequestHandler):
    server_version = "SWITCH-ZERO-Diagnostic/0.1"
    sys_version = ""

    def log_message(self, format: str, *args: object) -> None:
        # Avoid BaseHTTPRequestHandler's default log, which may include user input.
        return

    def _reply(self, status: int, payload: dict) -> None:
        body = (json.dumps(payload, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        route = urlsplit(self.path).path
        if route == "/":
            self._reply(200, {
                "project": "SWITCH-ZERO",
                "tool": "legacy-diagnostic",
                "purpose": "local HTTP request and response test",
                "console_connection": False,
                "exploit_payloads": False,
            })
            status = 200
        elif route == "/health":
            self._reply(200, {"status": "ok", "scope": "loopback-only"})
            status = 200
        elif route == "/info":
            self._reply(200, {
                "method": self.command,
                "http_version": self.request_version,
                "user_agent": self.headers.get("User-Agent", "")[:160],
                "path": route,
                "headers_collected": False,
            })
            status = 200
        else:
            self._reply(404, {"error": "not_found"})
            status = 404

        # Deliberately omit cookies, authorization, query strings, and full headers.
        print(json.dumps({
            "event": "request",
            "method": self.command,
            "path": route,
            "status": status,
            "user_agent": self.headers.get("User-Agent", "")[:160],
        }, ensure_ascii=False), flush=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    if not 0 <= args.port <= 65535:
        parser.error("port must be between 0 and 65535")

    server = ThreadingHTTPServer(("127.0.0.1", args.port), DiagnosticHandler)
    print(f"SWITCH-ZERO diagnostic server listening on http://127.0.0.1:{server.server_port}", flush=True)
    print("Loopback only. No DNS service, console connection, file serving, or exploit code.", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.", flush=True)
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
