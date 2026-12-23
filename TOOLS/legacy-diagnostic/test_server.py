"""Host-only tests for the loopback diagnostic HTTP server."""
from __future__ import annotations

from http.client import HTTPConnection
import json
import threading
import unittest

from server import DiagnosticHandler
from http.server import ThreadingHTTPServer


class DiagnosticServerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), DiagnosticHandler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.port = cls.server.server_port

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=2)

    def get_json(self, path):
        connection = HTTPConnection("127.0.0.1", self.port, timeout=2)
        connection.request("GET", path, headers={"User-Agent": "SWITCH-ZERO-test"})
        response = connection.getresponse()
        body = response.read()
        connection.close()
        return response.status, json.loads(body.decode("utf-8"))

    def test_root_discloses_safe_scope(self):
        status, payload = self.get_json("/")
        self.assertEqual(status, 200)
        self.assertFalse(payload["console_connection"])
        self.assertFalse(payload["exploit_payloads"])

    def test_health_route(self):
        status, payload = self.get_json("/health")
        self.assertEqual(status, 200)
        self.assertEqual(payload["status"], "ok")

    def test_info_route_does_not_collect_all_headers(self):
        status, payload = self.get_json("/info?ignored=1")
        self.assertEqual(status, 200)
        self.assertEqual(payload["path"], "/info")
        self.assertFalse(payload["headers_collected"])
        self.assertEqual(payload["user_agent"], "SWITCH-ZERO-test")

    def test_unknown_route_is_404(self):
        status, payload = self.get_json("/not-a-route")
        self.assertEqual(status, 404)
        self.assertEqual(payload["error"], "not_found")


if __name__ == "__main__":
    unittest.main()
