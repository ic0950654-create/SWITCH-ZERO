#!/usr/bin/env python3
"""Read-only LAN receiver for SWITCH-ZERO Mobile status; no device commands."""
import argparse
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


def safe_route_summary(path):
    if not path:
        return None
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        comparison = data.get("alternate_route_comparison")
        if not isinstance(comparison, dict):
            return None
        routes = comparison.get("routes", {})
        return {
            "status": comparison.get("status", "unknown"),
            "routes": {
                "direct_file": {"status": routes.get("direct_file", {}).get("status", "unknown")},
                "managed_installer": {"status": routes.get("managed_installer", {}).get("status", "unknown")},
            },
            "note": "Host-only dry-run summary; not a Switch authorization or install result.",
        }
    except (OSError, ValueError, TypeError):
        return None


def make_handler(route_result_path):
    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            if self.path != "/status":
                self.send_error(404)
                return
            try:
                length = int(self.headers.get("Content-Length", "0"))
                if length <= 0 or length > 8192:
                    self.send_error(413)
                    return
                payload = json.loads(self.rfile.read(length).decode("utf-8"))
                if (payload.get("app") != "SWITCH-ZERO-Mobile"
                        or payload.get("mode") != "simulation_only"
                        or payload.get("console_access") is not False):
                    self.send_error(400, "Invalid simulation-only status payload")
                    return
            except (ValueError, UnicodeDecodeError, AttributeError):
                self.send_error(400, "Invalid JSON")
                return

            reply = {
                "received": True,
                "mode": "simulation_only",
                "console_access": False,
                "alternate_route_comparison": safe_route_summary(route_result_path),
            }
            body = json.dumps(reply, ensure_ascii=False).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, fmt, *args):
            print("mobile-status:", fmt % args)

    return Handler


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", default="0.0.0.0")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--route-result", help="JSON output from secure_installer_flow.py")
    args = parser.parse_args()
    print("SWITCH-ZERO read-only receiver; simulation only. Use only on a trusted private LAN.")
    server = ThreadingHTTPServer((args.host, args.port), make_handler(args.route_result))
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\\nStopping receiver.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
